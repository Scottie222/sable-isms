---
title: Security strategy and three-year roadmap
version: 0.1
status: Draft
owner: CISO
approved_by:
approval_date:
next_review: 2027-12-01
classification: Public (demonstration only)
---

# Security strategy and three-year roadmap

## Purpose

This document sets the information security strategy of Sable Digital Bank (fictional) for 2027 to 2029. It links security work to the bank's business goals, the risks in the risk register and the findings of the first audit and tabletop exercise. All budget figures are invented for this demonstration project and are shown as indicative ranges in South African rand.

## Business context

Sable Digital Bank is a digital bank for retail and small business customers, with about 120 staff. The business plans to grow its customer base, add card products and move its Tier 1 services to a new cloud hosting provider. Each of these raises the amount of customer data held, the number of suppliers and the impact of an outage.

As a regulated bank, it must meet POPIA, the Joint Standard on Cybersecurity and Cyber Resilience and PCI DSS for card payments. Customers choose a digital bank on trust, so a serious breach threatens growth and the banking licence.

## Where the bank stands today

| Area | Position at December 2026 |
|---|---|
| Governance | ISMS scope, policy, roles and risk appetite written. Approval by the Board pending |
| Risk | 13 risks recorded, 1 Critical and 10 High, with a treatment plan, owners and dates |
| Controls | All 93 Annex A controls reviewed. 91 included and 2 excluded. None yet marked implemented |
| Policies | Eight core policies written. 11 supporting procedures still to be written |
| Platform security | Branch protection, dependency and secret scanning and code scanning in place on the code platform |
| Assurance | One internal audit and one tabletop exercise done, with findings logged |
| Operating evidence | Little yet. No measurements, access reviews or restore tests recorded |

## Strategic objectives

1. **Protect customers and their money.** Keep customer data and payments safe to a level the Board can defend to the regulator.
2. **Make the ISMS operate, not only exist.** Turn the written policies into daily practice, with records that prove it.
3. **Build detection and response that match the threat.** Find attacks quickly, respond in a controlled way and recover within the agreed times.
4. **Make security an enabler of delivery.** Build security into the development pipeline so that teams ship quickly and safely.
5. **Prove compliance continuously.** Replace once-a-year checking with automated evidence and regular reporting.
6. **Manage suppliers as part of the bank.** Know and control the risk that comes from every Tier 1 and Tier 2 supplier.

## Roadmap

### Year 1 (2027): foundation

**Theme:** approve, operate and close the biggest gaps.

| Initiative | What it delivers | Risks treated | Indicative budget |
|---|---|---|---|
| Identity and privileged access | Phishing-resistant MFA for all administrators, just-in-time admin access, a secrets vault, access reviews | R-001, R-005, R-010, R-013 | R1.2m to R1.8m |
| Secure development tooling | Secrets management in pipelines, dependency and code scanning on every change, signed commits | R-002, R-010 | R0.6m to R0.9m |
| Vulnerability management | A scanning service, patch deadlines and reporting | R-002 | R0.5m to R0.8m |
| Backup and recovery | Offline and immutable copies, quarterly restore tests | R-004, R-008 | R0.7m to R1.0m |
| Monitoring platform | Central logging, detection rules and alerting for production and the code platform | R-001, R-005, R-013 | R1.0m to R1.5m |
| Procedures and awareness | The 11 missing procedures, security training and phishing tests | R-007, R-009, R-011 | R0.3m to R0.5m |
| Independent assurance | An independent penetration test and an independent audit of the highest risk areas | All | R0.5m to R0.8m |
| People | A security engineer and a governance, risk and compliance analyst | All | R1.4m to R1.8m |
| **Total for Year 1** | | | **R6.2m to R9.1m** |

**Outcome measures:** policy set approved and released. All Critical and High risks treated or formally accepted. No privileged account without MFA. Restore test passed for all Tier 1 services. First management review cycle complete.

### Year 2 (2028): resilience

**Theme:** detect and respond around the clock, and prove resilience.

| Initiative | What it delivers | Risks treated | Indicative budget |
|---|---|---|---|
| 24-hour monitoring and response | A managed service or in-house rota, with agreed response times | R-001, R-004, R-013 | R2.0m to R3.0m |
| Third-party risk programme | Tooling and yearly reviews of every Tier 1 and Tier 2 supplier | R-006, R-007, R-012 | R0.5m to R0.8m |
| Resilience testing | Yearly failover test, full recovery exercise and two tabletop exercises | R-004, R-006, R-008 | R0.6m to R0.9m |
| Data protection tooling | Data discovery, classification and leakage prevention | R-003, R-011 | R0.8m to R1.2m |
| Certification | ISO/IEC 27001 stage 1 and stage 2 audits | All | R0.4m to R0.6m |
| People | Three security staff for the full year | All | R2.8m to R3.6m |
| **Total for Year 2** | | | **R7.1m to R10.1m** |

**Outcome measures:** ISO/IEC 27001 certificate obtained. Recovery time objective of 4 hours met in a test. Mean time to detect and contain recorded and falling. All Tier 1 suppliers assessed within the last year.

### Year 3 (2029): optimisation

**Theme:** automate, measure and refine.

| Initiative | What it delivers | Risks treated | Indicative budget |
|---|---|---|---|
| Automation and continuous control monitoring | Evidence collected automatically, with live dashboards for the Board | All | R1.0m to R1.5m |
| Quantitative risk analysis | Loss data and a quantitative model for the main risks | All | R0.4m to R0.7m |
| Advanced detection and red team exercises | Threat hunting and realistic attack simulations | R-001, R-005, R-013 | R0.8m to R1.2m |
| Surveillance audits and independent reviews | Yearly certification surveillance and an independent review of the ISMS | All | R0.5m to R0.8m |
| People | The team, with a threat intelligence analyst if justified | All | R3.0m to R3.8m |
| **Total for Year 3** | | | **R5.7m to R8.0m** |

**Outcome measures:** certification maintained. Quantified exposure reported for the top risks. Share of controls monitored automatically rising each quarter.

### Three-year total

The indicative total for 2027 to 2029 is **R19.0m to R27.2m**, spread across the three years. These figures are placeholders for a demonstration. A real budget would be built with quotes and compared with the bank's technology and operating budgets.

## Business case: identity and privileged access

This is the first investment to approve, because it treats the Critical risk R-013 and two High risks that share the same cause.

**The problem.** Administrator accounts and developer credentials give an attacker the keys to the whole platform. The risk register scores R-013 (cloud administrator takeover) at 20, which is Critical, and R-001 (developer credentials) and R-005 (misuse of privileged access) at 15 each. The tabletop exercise showed that the bank could not say which secrets were stored where.

**The proposal.** Fund the identity and privileged access programme in Year 1, at an indicative R1.2m to R1.8m. It delivers phishing-resistant MFA for all administrators, just-in-time administrator access, a secrets vault with rotation, and quarterly access reviews.

**Options considered.**

| Option | Cost | Effect on risk | Verdict |
|---|---|---|---|
| Do nothing | None | R-013 stays Critical. Three of the top five risks stay open | Not acceptable, and outside the risk appetite |
| MFA only | Low | Reduces sign-in attacks but leaves standing admin rights and stored secrets | Partial. Residual scores stay above target |
| Full programme | R1.2m to R1.8m | Takes R-013 from 20 to 8, R-001 from 15 to 8, R-005 from 15 to 8 and R-010 from 15 to 8 | Recommended |

**Benefits.** Four risks move from High or Critical to Medium. A breach of customer data would be at the top of the impact scale in the risk methodology, which means loss above R50 million and a threat to the licence. The programme also meets a condition of the new hosting contract and supports Annex A controls 5.17, 5.18, 8.2, 8.5 and 8.24.

**What is not claimed.** The risk method is qualitative, so this case does not state an expected loss figure. A quantitative case becomes possible once the bank has loss data, as planned for Year 3.

**Measures of success.** Zero privileged accounts without MFA. Zero standing administrator accounts. Every key and secret in the vault and on a rotation schedule. Quarterly access reviews done on time.

## Dependencies and risks to the plan

| Dependency or risk | What happens if it fails | Response |
|---|---|---|
| Budget is not approved | Treatment dates slip and risks stay above appetite | Fund the Critical and High risk work first, and record any risk accepted by the Board |
| Security hiring is delayed | Procedures and operating evidence fall behind | Use a managed service or contractors for the gap |
| The hosting provider migration is delayed | Controls must be built twice | Build controls in a way that moves with the workloads |
| Engineering time is limited | Delivery of product work competes with security work | Agree a protected share of engineering time and report it to the executive |
| Regulator requirements change | Plan and controls need rework | Track the official publications and review the plan every quarter |
| Supplier fails to meet conditions | Contract signature is delayed | Keep the existing provider until conditions are met |

## Governance of the plan

- The CISO reports progress to the executive every month and to the Board every quarter, using the board report
- The management review checks progress against the roadmap each quarter
- Each initiative has a named owner, a start and end date, a budget and a measure of success, and is tracked as a GitHub Issue
- Changes to the plan, the budget or the order of work are decided by the executive and recorded in the decisions document

## Review

This strategy and roadmap are reviewed at least once a year and after any major change to the business, the threat picture or the regulators.
