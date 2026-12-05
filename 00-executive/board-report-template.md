---
title: Quarterly board security report, Q4 2026
version: 0.1
status: Draft
owner: CISO
approved_by:
approval_date:
next_review: 2027-03-08
classification: Public (demonstration only)
---

# Quarterly board security report, Q4 2026

Prepared for the Board of Sable Digital Bank (fictional) by the CISO, on 5 December 2026. All figures come from the registers in this repository. A measure that has not yet been recorded is shown as not yet measured and is not estimated.

## Executive summary

The ISMS has been designed and documented in six weeks. The scope, policies, risk method, registers and controls are in place, the main branch of the repository is protected, and an internal audit and a tabletop exercise have already tested the design.

The ISMS is not yet operating. The documents are drafts that the Board has not approved, treatment actions are not yet tracked, and no performance measures have been recorded. These gaps are expected at this stage, and each one has an owner and a date.

**Three things the Board should know:**

1. One Critical risk needs action this month. A takeover of a cloud administrator account could compromise the whole platform. The treatment is due by 31 December 2026.
2. The first internal audit found 1 major nonconformity, which is that the policies are not yet approved. The Board's decision below closes it.
3. A tabletop exercise showed that the bank could not state its regulatory incident reporting deadline or its breach notification steps. Both are being fixed.

## Decisions requested

| # | Decision | Recommendation | Impact if deferred |
|---|---|---|---|
| 1 | Approve the information security policy and the risk appetite statement, and note the approval of the supporting policy set by the CEO | Approve at this meeting | The major audit finding stays open, and the ISMS cannot be certified |
| 2 | Note that the Critical risk R-013 must be treated by 31 December 2026, and require weekly progress reports from the Head of Technology | Note and require reports | A single compromised administrator account could expose customer data and stop services |
| 3 | Ask the CISO to present a security budget and a three year roadmap in January 2027 | Agree | The treatment actions have no funding or engineering time in the first quarter |
| 4 | Confirm the schedule of quarterly management reviews, the next on 8 March 2027 | Confirm | The review required by the standard is not held |

## Risk position

The risk register holds 13 risks. Their position before and after planned treatment is shown below.

| Rating | Before treatment | After treatment |
|---|---|---|
| Critical | 1 | 0 |
| High | 10 | 0 |
| Medium | 2 | 11 |
| Low | 0 | 2 |

### Risk heatmap before treatment

The numbers are risk identifiers from the register.

| Likelihood | Impact 1 | Impact 2 | Impact 3 | Impact 4 | Impact 5 |
|---|---|---|---|---|---|
| 5 Almost certain | | | | | |
| 4 Likely | | | | R-002, R-007 | R-013 |
| 3 Possible | | | R-009 | R-006, R-008 | R-001, R-004, R-005, R-010 |
| 2 Unlikely | | | R-012 | | R-003, R-011 |
| 1 Rare | | | | | |

### Top five risks

| Rank | Risk | Score | Treatment | Owner | Due |
|---|---|---|---|---|---|
| 1 | R-013 Cloud administrator account taken over | 20 Critical | Phishing-resistant MFA, no standing admin rights, alerts on new locations | Head of Technology | 2026-12-31 |
| 2 | R-002 Vulnerable third-party dependency exploited | 16 High | Dependency and code scanning, patch deadlines, merge blocks for critical findings | Head of Engineering | 2027-02-28 |
| 3 | R-007 Fraudulent accounts through weak identity verification | 16 High | Second verification check, fraud monitoring, supplier performance review | Head of Operations | 2027-03-02 |
| 4 | R-001 Developer credentials compromised | 15 High | MFA for all members, short-lived tokens, secret scanning | Head of Engineering | 2027-03-02 |
| 5 | R-004 Ransomware on core banking | 15 High | Quarterly restore tests, offline backup copy, stronger email and endpoint protection | Head of Technology | 2027-03-02 |

### Risks outside appetite

Every risk rated High or Critical is outside the risk appetite until it is treated. All 11 have a due date within the limits of the risk appetite statement. No exception has been requested, and none has been approved.

## Key risk and performance indicators

| Indicator | Target | Previous quarter | This quarter | Trend |
|---|---|---|---|---|
| Critical vulnerabilities older than 14 days | 0 | No data | Not yet measured | Dependency scanning is on, first report due January |
| Privileged accounts without MFA | 0 | No data | Not yet measured | Check due before 31 December for cloud administrators |
| Risk treatment actions past their due date | Under 5 percent | No data | 0 percent, no action is due yet | Not applicable |
| Staff who completed security awareness training | 95 percent | No data | 0 percent, no training delivered | Training procedure to be written |
| Phishing simulation click rate | Under 5 percent | No data | Not yet measured | First test planned for the first quarter |
| Tier 1 suppliers without a current assessment | 0 | No data | 0 of 1, the cloud hosting provider has been assessed | Conditions to be met before contract signature |

This is the first report, so there is no earlier quarter to compare with.

## Incidents and near misses

There have been no real incidents. A tabletop exercise was held on 5 December 2026 for a leaked developer token that leads to exposure of customer data. It produced seven findings, of which 3 are High: no written breach notification procedure, an unknown regulatory reporting deadline, and no inventory of secrets stored in code. Each has an owner and a date.

## Regulatory and audit

- **Regulators:** the Joint Standard on Cybersecurity and Cyber Resilience applies. The mapping of its themes is done. The clause numbers and incident reporting deadline are being taken from the official text, due by 4 January 2027.
- **Privacy:** the Data Protection Officer has reviewed the data protection policy, and a breach notification procedure is being written.
- **Internal audit:** audit IA-2026-01 found 1 major nonconformity, 4 minor nonconformities, 3 observations and 2 opportunities for improvement. The audit was a simulation by the author of the ISMS, so it is not independent assurance. Independent audits are in the 2027 programme.
- **Certification:** not yet started. It needs approved documents, evidence that the controls operate, and at least one full management review cycle.

## Supplier position

The cloud hosting provider, which supports all Tier 1 services, was assessed and approved with conditions. Four conditions must be met before the contract is signed: MFA for all cloud administrators, approval of the remote support arrangement, a shorter incident notice period and a right to approve new sub-processors.

## Roadmap progress

| Phase | Planned | Status |
|---|---|---|
| ISMS foundation: scope, policies, risk assessment, controls | Year 1 | Documents complete, approval pending |
| Protection of the code and document platform | Year 1 | Done: branch protection, dependency and secret scanning, code scanning |
| Procedures and operating evidence | Year 1 | Not started. 11 procedures to be written |
| Monitoring, response and resilience | Year 2 | Policies written. Tools and testing to follow |
| Automation and quantitative risk | Year 3 | Not started |

## Next steps

1. Approve the policy set and tag the first approved release
2. Treat the Critical risk R-013 by 31 December 2026
3. Raise and track every treatment action and audit finding as an Issue
4. Present the budget and roadmap to the Board in January 2027
5. Write the priority procedures and record the first measurements before the management review on 8 March 2027
