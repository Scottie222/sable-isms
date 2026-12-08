# Sable Digital Bank: ISMS portfolio project

> **Disclaimer.** This repository is a demonstration project. Sable Digital Bank (Pty) Ltd is a fictional organisation. All data, names, risks, figures and suppliers are invented. Nothing here describes a real company or constitutes legal or compliance advice.

## What this is

A worked implementation of an Information Security Management System aligned to ISO/IEC 27001:2022, built and run from the point of view of a CISO at a South African digital bank. It covers POPIA, the Joint Standard on Cybersecurity and Cyber Resilience and PCI DSS where cards are in scope.

The repository is operated as a controlled ISMS. Documents change only through pull requests, the main branch is protected, automated checks must pass before anything is merged, risk actions and audit findings are tracked as Issues, and releases mark each stage of the work.

## One-page summary

**Scope.** The ISMS covers the design, development, operation and support of the bank's digital banking services, including software development on GitHub, customer and transaction data, staff and suppliers, with offices in Johannesburg and remote working. Card scheme infrastructure, customers' own devices and the marketing website are out of scope, with reasons recorded.

**Top five risks and how they are treated.**

| Risk | Score | Treatment |
|---|---|---|
| R-013 Cloud administrator account taken over | 20 Critical | Phishing-resistant MFA, no standing admin rights, alerts on new locations. Due 2026-12-31 |
| R-002 Vulnerable third-party dependency exploited | 16 High | Dependency and code scanning, patch deadlines, merge blocks for critical findings |
| R-007 Fraudulent accounts through weak identity verification | 16 High | Second verification check, fraud monitoring, supplier performance review |
| R-001 Developer credentials compromised | 15 High | MFA for all members, short-lived tokens, secret scanning |
| R-004 Ransomware on core banking | 15 High | Quarterly restore tests, offline backup copy, stronger email and endpoint protection |

Every risk has a treatment plan, a named owner and a GitHub Issue that tracks the work.

**Three decisions and their trade-offs.** The full list is in the [decisions document](docs/decisions-and-tradeoffs.md).

1. A qualitative 5x5 risk method, because a young bank has no loss data. The cost is less precision.
2. All target dates were moved to match the response times in the risk appetite statement, after a check found High risks with dates beyond 90 days.
3. Branch protection with 0 required approvals, because a single maintainer cannot approve their own pull request. Compensating controls are the required checks, the permanent pull request record, secret and dependency scanning and release tags.

**Current position.**

| Area | Status |
|---|---|
| Statement of Applicability | 93 controls reviewed, 91 included, 2 excluded with reasons. None yet marked implemented |
| Policies | 8 core policies written and approved by the CEO (fictional) on 2026-12-05, with Board ratification requested |
| Procedures | 3 of 11 written in draft. The other 8 are scheduled, with dates, in the procedure index |
| Risk | 20 assets and 13 risks. Every treatment action and every tabletop finding is tracked as an Issue, and each risk owner's acceptance is recorded |
| Assurance | 1 internal audit, 1 tabletop exercise and 1 supplier assessment done |
| Audit findings | 1 major and 4 minor nonconformities were raised. 4 are closed with a recorded verification. 1 is open with a plan, due 2027-03-05. 3 observations and 2 opportunities for improvement are open |
| Platform controls | Branch protection tested. Dependabot, CodeQL, secret scanning and push protection are on |

**Next 12 months.**

- Treat the Critical risk R-013 by the end of December 2026
- Write the remaining eight procedures and approve them at the management review on 2027-03-08, which closes the last audit finding
- Record the first measurements against the security objectives and key risk indicators
- Present the budget and roadmap to the Board, then begin the independent audit programme

## Where to look first

If you have five minutes, read these in order:

1. [Scope statement](01-context/scope-statement.md) and [risk appetite statement](00-executive/risk-appetite-statement.md)
2. [Risk register](02-risk/risk-register.csv) and [risk treatment plan](02-risk/risk-treatment-plan.md)
3. [Quarterly board report](00-executive/board-report-template.md) and [security strategy and roadmap](00-executive/security-strategy-and-roadmap.md)
4. [Internal audit report](07-internal-audit/audit-report-ia-2026-01.md) and [tabletop exercise report](12-exercises/tabletop-scenario-template.md)
5. [Decisions and trade-offs](docs/decisions-and-tradeoffs.md)

## Repository map

| Folder | Contents | ISO 27001 clause |
|---|---|---|
| `00-executive/` | Risk appetite, strategy and roadmap, board report | 5, 6, 9.3 |
| `01-context/` | Scope, interested parties, information security policy, roles | 4, 5 |
| `02-risk/` | Methodology, asset and risk registers, treatment plan | 6.1, 8.2, 8.3 |
| `03-soa/` | Statement of Applicability for all 93 Annex A controls | 6.1.3 |
| `04-policies/` | Eight core policies and a policy template | 5.2, 7.5 |
| `05-procedures/` | Procedure index and the first three procedures | 7.5, 8.1 |
| `06-records/` | Evidence screenshots and an evidence index | 7.5 |
| `07-internal-audit/` | Audit plan and the first audit report | 9.2 |
| `08-management-review/` | Minutes of the first management review | 9.3 |
| `09-github-controls/` | GitHub security baseline with status and evidence | Annex A 8.x |
| `10-regulatory/` | POPIA, Joint Standard and PCI DSS mapping | 4.2, A.5.31 |
| `11-third-party/` | Vendor tiering, questionnaire and a sample assessment | A.5.19 to A.5.22 |
| `12-exercises/` | Tabletop exercise report | A.5.24 to A.5.27 |
| `docs/` | Decisions and trade-offs, six-week plan | n/a |
| `.github/` | Workflows, scripts, issue and pull request templates | n/a |

## How the repository acts as a controlled ISMS

- **Document control.** Every document has a version, status, owner and review date. Changes arrive by pull request, and the history shows who changed what and why.
- **Enforced route.** The main branch cannot be deleted or force pushed, and a direct commit is blocked. This was tested, and the evidence is in the records folder.
- **Automated checks.** On every pull request, a script confirms that all 93 Annex A controls are present and that excluded controls carry a justification and implemented controls carry evidence. Another script flags documents past their review date, and a Markdown check keeps documents consistent.
- **Security scanning.** Dependabot watches the workflow dependencies, CodeQL scans the workflow files, and secret scanning with push protection is on.
- **Tracking.** Treatment actions, audit findings and nonconformities are Issues, using templates, and each closure carries a written verification.
- **Releases.** Each stage of the work is tagged, from the first scaffold to the approved policy set in v1.0 and the finishing release in v1.1.

## Limits of this project

Stating the limits is part of the evidence.

- It is a demonstration by one person. The author wrote the ISMS, ran the audit and played every role, so the audit is a simulation and not independent assurance, and the approvals are simulated.
- No control is marked implemented, because operating records do not yet exist.
- Eight of the 11 supporting procedures are scheduled and not yet written.
- The Joint Standard clause numbers and the incident reporting deadline are left to be taken from the official text.
- The required approvals on the main branch are set to 0, for the reason given in decision D-03.
- Budget figures in the strategy are invented placeholders.

## Version history

See the [changelog](CHANGELOG.md) and the [releases page](../../releases). Each release marks one stage of the build.
