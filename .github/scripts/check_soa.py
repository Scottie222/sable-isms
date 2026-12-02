#!/usr/bin/env python3
"""Validate the Statement of Applicability workbook.

Layout (sheet 1, one control per row, section rows ignored):
  A  Control number        D  Controls Included (Yes or No)
  E  Control Applicable (X)  F  Control Implemented (X)
  G to J  Reason for Selection (X): legal, contractual, business, risk assessment
  K  Reference to control document or evidence
  L  Justification for non-selection

Rules:
  * All 93 ISO/IEC 27001:2022 Annex A controls appear exactly once.
  * Controls Included is Yes or No.
  * A control marked No needs a justification and must not be marked applicable or implemented.
  * A control marked Yes must be marked applicable.
  * A control marked Implemented needs an evidence reference.
  * Warning only: an included control with no reason for selection ticked.
"""
import os, pathlib, re, sys
from openpyxl import load_workbook

ROOT = pathlib.Path(__file__).resolve().parents[2]
SOA = ROOT / "03-soa" / "statement-of-applicability.xlsx"
ID = re.compile(r"^\d+\.\d+$")


def expected_ids():
    counts = {5: 37, 6: 8, 7: 14, 8: 34}
    return {f"{theme}.{n}" for theme, total in counts.items() for n in range(1, total + 1)}


def mark(v):
    return v is not None and str(v).strip().upper() == "X"


def text(v):
    return "" if v is None else str(v).strip()


def main():
    ws = load_workbook(SOA, data_only=True).worksheets[0]
    errors, warnings, rows = [], [], []
    for r in ws.iter_rows(min_row=8):
        cid = text(r[0].value)
        if ID.match(cid):
            rows.append((cid, r))

    seen = {}
    for cid, _ in rows:
        seen[cid] = seen.get(cid, 0) + 1
    expected = expected_ids()
    errors += [f"Missing control {c}" for c in sorted(expected - set(seen))]
    errors += [f"Unknown control {c}" for c in sorted(set(seen) - expected)]
    errors += [f"Duplicate control {c}" for c, n in seen.items() if n > 1]

    summary = {"Included and implemented": 0, "Included, not yet implemented": 0, "Excluded": 0}
    for cid, r in rows:
        included, applicable, implemented = text(r[3].value), mark(r[4].value), mark(r[5].value)
        reasons = any(mark(r[i].value) for i in range(6, 10))
        evidence, justification = text(r[10].value), text(r[11].value)
        if included not in ("Yes", "No"):
            errors.append(f"{cid}: Controls Included must be Yes or No")
            continue
        if included == "No":
            summary["Excluded"] += 1
            if not justification:
                errors.append(f"{cid}: excluded control needs a justification for non-selection")
            if applicable or implemented:
                errors.append(f"{cid}: excluded control must not be marked applicable or implemented")
            continue
        if not applicable:
            errors.append(f"{cid}: included control must be marked applicable")
        if implemented:
            summary["Included and implemented"] += 1
            if not evidence:
                errors.append(f"{cid}: implemented control needs an evidence reference")
        else:
            summary["Included, not yet implemented"] += 1
        if not reasons:
            warnings.append(f"{cid}: no reason for selection ticked")

    lines = [f"## SoA coverage ({len(rows)} of {len(expected)} controls listed)", "",
             "| Status | Count |", "|---|---|"]
    lines += [f"| {k} | {v} |" for k, v in summary.items()]
    report = "\n".join(lines)
    print(report)
    out = os.environ.get("GITHUB_STEP_SUMMARY")
    if out:
        with open(out, "a", encoding="utf-8") as fh:
            fh.write(report + "\n")

    if warnings:
        print(f"\nWarnings ({len(warnings)}): included controls still need a reason for selection.")
        for w in warnings[:10]:
            print(f" - {w}")
        if len(warnings) > 10:
            print(f" ... and {len(warnings) - 10} more")
    if errors:
        print("\nErrors:")
        for e in errors:
            print(f" - {e}")
        sys.exit(1)
    print("\nSoA check passed.")


if __name__ == "__main__":
    main()
