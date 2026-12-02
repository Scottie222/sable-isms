# Sable Digital Bank: ISMS Portfolio Project

> **Disclaimer.** This repository is a demonstration project. Sable Digital Bank (Pty) Ltd is a fictional
> organisation. All data, names, risks and metrics are invented. Nothing here describes a real company or
> constitutes legal or compliance advice.

## Purpose

This project shows how an Information Security Management System aligned to ISO/IEC 27001:2022 can be
designed, run and reported on from a CISO perspective, with a South African banking context
(POPIA, the Joint Standard on Cybersecurity and Cyber Resilience, and PCI DSS where cards are in scope).

The repository itself is operated as a controlled ISMS: documents change through pull requests, approvals are
enforced by CODEOWNERS and branch rules, releases mark approved policy sets, and risk actions and audit findings
are tracked as Issues.

## One-page summary

Complete this section last. Suggested content:

- Scope in two sentences
- The top five risks and how they are treated
- Three decisions you made and the trade-offs behind them
- Current control implementation status (from the SoA check summary)
- What you would do in the next 12 months

## Repository map

| Folder | Contents | ISO 27001 clause |
|---|---|---|
| `00-executive/` | Risk appetite, strategy and roadmap, board report | 5, 6, 9.3 |
| `01-context/` | Scope, interested parties, ISMS policy, roles | 4, 5 |
| `02-risk/` | Methodology, asset and risk registers, treatment plan | 6.1, 8.2, 8.3 |
| `03-soa/` | Statement of Applicability for all 93 Annex A controls | 6.1.3 |
| `04-policies/` | Policy template and worked examples | 5.2, 7.5 |
| `05-procedures/` | Operating procedures | 7.5, 8.1 |
| `06-records/` | Evidence and record templates | 7.5 |
| `07-internal-audit/` | Audit plan, checklist, report | 9.2 |
| `08-management-review/` | Agenda and minutes | 9.3 |
| `09-github-controls/` | GitHub organisation security baseline | Annex A 8.x |
| `10-regulatory/` | POPIA, Joint Standard and PCI DSS mapping | 4.2, A.5.31 |
| `11-third-party/` | Vendor tiering and due diligence | A.5.19 to A.5.22 |
| `12-exercises/` | Tabletop exercise scenario and after-action report | A.5.24 to A.5.27 |
| `docs/` | Decisions and trade-offs | n/a |
| `.github/` | Workflows, scripts, issue and PR templates, CODEOWNERS | n/a |

## Getting started (first week)

1. Replace the placeholder handles in `.github/CODEOWNERS` with your own.
2. Create a repository ruleset for `main` using the settings in `09-github-controls/github-baseline.md`.
3. Enable Dependabot alerts, secret scanning with push protection, and code scanning.
4. Complete `01-context/scope-statement.md` and `01-context/isms-policy.md`.
5. Open one Issue per phase in the six-week plan (see `docs/six-week-plan.md`).
6. Work on a branch, open a pull request, merge, then tag `v0.1`.

## Automated checks

The `ISMS checks` workflow runs on every pull request and weekly:

- `check_soa.py` confirms all 93 Annex A controls are present and that exclusions and "Implemented"
  statuses carry justification and evidence.
- `check_review_dates.py` fails when a controlled document is past its `next_review` date.
- Markdown lint keeps documents consistent.

Run locally with `python .github/scripts/check_soa.py`.

## Version history

See `CHANGELOG.md`.
