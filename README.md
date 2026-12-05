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

**Three decisions and their trade-offs.** The full list is in the [decisions document](docs/decisions-and-tradeoffs.md).

1. A qualitative 5x5 risk method, because a young bank has no loss data. The cost is less precision.
2. All target dates were moved to match the response times in the risk appetite statement, after a check found High risks with dates beyond 90 days.
3. Branch protection with 0 required approvals, because a single maintainer cannot approve their own pull request. Compensating controls are the required checks, the permanent pull request record, secret and dependency scanning and release tags.

**Current position.**

| Area | Status |
|---|---|
| Statement of Applicability | 93 controls reviewed, 91 included, 2 excluded with reasons. None yet marked implemented |
| Policies | 8 core policies written. 11 supporting procedures still to be written |
| Risk | 20 assets and 13 risks, with a treatment plan, owners and dates |
| Assurance | 1 internal audit, 1 tabletop exercise and 1 supplier assessment done |
| Audit findings | 1 major and 4 minor nonconformities, 3 observations, 2 opportunities for improvement |
| Platform controls | Branch protection tested, Dependabot, CodeQL, secret scanning and push protection on |
| Approval | All documents are drafts. A management review has recorded the decision to approve them |

**Next 12 months.**

- Approve the policy set and tag the first approved release
- Treat the Critical risk R-013 by the end of December
- Raise every treatment action and audit finding as an Issue, and close them with evidence
- Write the
