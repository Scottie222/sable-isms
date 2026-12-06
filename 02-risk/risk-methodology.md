---
title: Risk assessment and treatment methodology
version: 0.1
status: Approved
owner: CISO
approved_by: Chief Executive Officer (fictional)
approval_date: 2026-12-05
next_review: 2027-12-01
classification: Public (demonstration only)
---

# Risk assessment and treatment methodology

## Purpose

This document explains how Sable Digital Bank identifies, scores and treats information security risks. It supports clause 6.1 of ISO/IEC 27001:2022 and works together with the risk appetite statement. Sable Digital Bank is a fictional organisation created for this demonstration project.

## Scope

The methodology applies to all assets, services and processes inside the ISMS scope. Assets are listed in the asset register and risks are recorded in the risk register.

## Roles

| Role | Part in risk management |
|---|---|
| CISO | Owns this methodology, challenges scores and reports risk to the board |
| Risk owner | A named manager who understands the risk, accepts it or makes sure it is treated |
| Asset owner | Keeps the asset record current and helps assess risks to the asset |
| CEO | Accepts High risks that cannot be treated in time |
| Board | Accepts Critical risks and approves the risk appetite |

## Approach

The bank uses an asset and scenario based approach with five steps.

1. **Identify assets.** List information, applications, platforms and devices in the asset register, each with an owner and a criticality score.
2. **Identify risks.** For each important asset, describe a realistic scenario: a threat that exploits a weakness and causes harm.
3. **Score the inherent risk.** Score likelihood and impact as if no extra controls were in place beyond the basics.
4. **Decide the treatment.** Choose to mitigate, transfer, avoid or accept, and link the controls from Annex A that apply.
5. **Score the residual risk.** Score again after treatment to show the expected result, then monitor.

## Likelihood

| Score | Level | Description |
|---|---|---|
| 1 | Rare | Not expected in the next 3 years |
| 2 | Unlikely | Could happen once in 3 years |
| 3 | Possible | Could happen once a year |
| 4 | Likely | Could happen several times a year |
| 5 | Almost certain | Expected monthly or more often |

## Impact

The impact score is the highest score across the four areas below.

| Score | Level | Financial loss | Customers | Regulatory | Operations |
|---|---|---|---|---|---|
| 1 | Negligible | Under R50 000 | No customers affected | No regulatory interest | No service impact |
| 2 | Minor | R50 000 to R500 000 | A few customers affected, minor inconvenience | Informal query | Short disruption, under 1 hour |
| 3 | Moderate | R500 000 to R5 million | Many customers affected | Formal query or reportable event | Disruption of 1 to 4 hours |
| 4 | Major | R5 million to R50 million | Customer harm or data breach | Regulator action or fine | Disruption of 4 to 24 hours |
| 5 | Severe | Over R50 million | Widespread customer harm | Threat to the banking licence | Disruption over 24 hours |

## Scoring matrix

The risk score is likelihood multiplied by impact.

| Likelihood | Impact 1 | Impact 2 | Impact 3 | Impact 4 | Impact 5 |
|---|---|---|---|---|---|
| 5 Almost certain | 5 | 10 | 15 | 20 | 25 |
| 4 Likely | 4 | 8 | 12 | 16 | 20 |
| 3 Possible | 3 | 6 | 9 | 12 | 15 |
| 2 Unlikely | 2 | 4 | 6 | 8 | 10 |
| 1 Rare | 1 | 2 | 3 | 4 | 5 |

## Risk ratings and required response

| Score | Rating | Required response | Who may accept the risk |
|---|---|---|---|
| 1 to 4 | Low | Accept and monitor | Risk owner |
| 5 to 9 | Medium | Treat within 180 days, or accept with sign-off | Head of department |
| 10 to 16 | High | Treat within 90 days | CEO |
| 20 to 25 | Critical | Treat within 30 days | Board |

These limits match the risk appetite statement. A risk that stays open beyond its limit needs a written exception.

## Treatment options

- **Mitigate:** add or strengthen controls to reduce likelihood or impact. This is the usual choice.
- **Transfer:** share the risk, for example through insurance or a contract with a supplier.
- **Avoid:** stop the activity that creates the risk.
- **Accept:** keep the risk as it is, with the sign-off shown in the table above.

Every mitigation is linked to the Annex A controls it relies on, and to a GitHub Issue that tracks the action until it is closed with evidence.

## Residual risk

After treatment, the residual risk is scored and recorded. If it is still above appetite, the risk goes back to the owner with a further treatment plan or a formal acceptance.

## Risk register

Each risk in the register records:

- A risk ID and a short title
- The asset affected
- The threat and the weakness
- Likelihood, impact and inherent score
- The treatment option and the Annex A controls
- The owner and the target date
- Residual likelihood, impact and score
- The status and a link to the GitHub Issue

## Review

The risk register is reviewed every quarter and after any major incident, change or new threat. This methodology is reviewed at least once a year.
