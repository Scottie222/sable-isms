#!/usr/bin/env python3
"""Flag controlled documents whose next_review date has passed."""
import datetime, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
PATTERN = re.compile(r"^next_review:\s*(\d{4}-\d{2}-\d{2})\s*$", re.M)
SKIP = {".github", "node_modules"}

def main():
    today = datetime.date.today()
    overdue, checked = [], 0
    for path in sorted(ROOT.rglob("*.md")):
        if any(part in SKIP for part in path.relative_to(ROOT).parts):
            continue
        head = path.read_text(encoding="utf-8")[:600]
        if not head.startswith("---"):
            continue
        m = PATTERN.search(head)
        if not m:
            continue
        checked += 1
        due = datetime.date.fromisoformat(m.group(1))
        if due < today:
            overdue.append((path.relative_to(ROOT), due))
    print(f"Checked {checked} controlled documents.")
    if overdue:
        print("Overdue for review:")
        for p, d in overdue:
            print(f" - {p} (due {d})")
        sys.exit(1)
    print("No documents overdue for review.")

if __name__ == "__main__":
    main()
