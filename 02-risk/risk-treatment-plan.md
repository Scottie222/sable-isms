---
title: Risk treatment plan
version: 0.1
status: Draft
owner: CISO
approved_by:
approval_date:
next_review: 2027-12-01
classification: Public (demonstration only)
---

# Risk treatment plan

## Purpose

This plan sets out how Sable Digital Bank treats the risks recorded in the risk register that are rated Medium or above, with the actions, owners and dates. It follows the risk methodology and the response times in the risk appetite statement. Sable Digital Bank is a fictional organisation created for this demonstration project.

## Summary

| Rating | Risks | Required response time |
|---|---|---|
| Critical (20 to 25) | 1 | 30 days |
| High (10 to 16) | 10 | 90 days |
| Medium (5 to 9) | 2 | 180 days, or accepted with sign-off |

The plan was prepared on 3 December 2026. Critical risks are due by 2 January 2027 and High risks by 3 March 2027.

## Treatment actions

Each action is tracked as a GitHub Issue using the risk treatment template and closed only when evidence is attached.

| Risk | Rating | Treatment actions | Annex A controls | Owner | Due |
|---|---|---|---|---|---|
| R-013 Cloud administrator account takeover | Critical (20) | Enforce phishing-resistant MFA on all cloud admin accounts, remove standing admin rights, alert on admin sign-ins from new locations | 5.23, 8.2, 8.5, 8.16 | Head of Technology | 2026-12-31 |
| R-002 Vulnerable third-party dependency | High (16) | Enable dependency and code scanning on every repository, block merges on critical findings, set patch deadlines (14 days critical, 30 days high) | 5.21, 8.8, 8.28, 8.29 | Head of Engineering | 2027-02-28 |
| R-007 Fraudulent accounts through weak identity verification | High (16) | Add a second verification check for high-risk sign-ups, monitor onboarding for fraud patterns, review the verification supplier's performance | 5.19, 8.16, 8.26 | Head of Operations | 2027-03-02 |
| R-001 Developer credentials compromised | High (15) | Enforce MFA for all GitHub members, replace long-lived tokens with short-lived ones, turn on secret scanning with push protection | 5.17, 8.2, 8.4, 8.5 | Head of Engineering | 2027-03-02 |
| R-004 Ransomware on core banking | High (15) | Test restoration of backups every quarter, keep an offline copy, tighten email filtering and endpoint protection | 5.29, 5.30, 8.7, 8.13 | Head of Technology | 2027-03-02 |
| R-005 Privileged access misused | High (15) | Move to just-in-time admin access, run quarterly access reviews, log and review all privileged activity | 5.18, 8.2, 8.5, 8.15 | IT Manager | 2027-02-15 |
| R-010 Keys or secrets leaked | High (15) | Move secrets into a managed vault, scan code and logs for secrets, rotate keys on a fixed schedule | 5.17, 8.4, 8.24 | Head of Engineering | 2027-03-02 |
| R-006 Payment gateway outage | High (12) | Agree availability targets with the provider, design a fallback route for critical payments, test failover | 5.22, 5.30, 8.14 | Head of Technology | 2027-03-02 |
| R-008 Outage from a failed change | High (12) | Require peer review and a tested rollback plan for production changes, use staged releases | 8.29, 8.31, 8.32 | Head of Technology | 2027-03-02 |
| R-003 Personal information exposed through cloud misconfiguration | High (10) | Apply a secure configuration baseline, scan cloud storage for public access, require encryption | 5.23, 5.34, 8.3, 8.9 | Data Protection Officer | 2027-03-02 |
| R-011 Late breach notification to the regulator | High (10) | Write a breach notification procedure with decision points, name the decision makers, run a tabletop exercise | 5.24, 5.26, 5.31, 5.34 | Data Protection Officer | 2027-03-02 |
| R-009 Lost or stolen laptop | Medium (9) | Confirm full disk encryption on every laptop, enable remote wipe, remind staff of reporting steps | 6.7, 7.9, 8.1 | IT Manager | 2027-02-28 |
| R-012 Notification service abused for phishing | Medium (6) | Accept, and review the provider's security evidence each year | 5.19, 5.22 | Head of Engineering | 2027-06-30 |

## Residual risk and acceptance

After the actions are complete, each risk is scored again. A risk that stays above its allowed level goes back to the owner with a further plan.

| Risk | Residual score | Residual rating | Accepted by | Status |
|---|---|---|---|---|
| R-013 | 8 | Medium | Head of department | Pending completion of actions |
| R-001 | 8 | Medium | Head of department | Pending completion of actions |
| R-002 | 8 | Medium | Head of department | Pending completion of actions |
| R-004 | 8 | Medium | Head of department | Pending completion of actions |
| R-005 | 8 | Medium | Head of department | Pending completion of actions |
| R-010 | 8 | Medium | Head of department | Pending completion of actions |
| R-007 | 9 | Medium | Head of department | Pending completion of actions |
| R-006 | 6 | Medium | Head of department | Pending completion of actions |
| R-008 | 6 | Medium | Head of department | Pending completion of actions |
| R-003 | 5 | Medium | Head of department | Pending completion of actions |
| R-011 | 4 | Low | Risk owner | Pending completion of actions |
| R-009 | 4 | Low | Risk owner | Pending completion of actions |
| R-012 | 6 | Medium | Head of department | Accepted |

## Monitoring

The CISO reviews progress each month and reports overdue actions to the executive. Overdue High or Critical actions need a written exception, as set out in the risk appetite statement. The full register is reviewed every quarter.
