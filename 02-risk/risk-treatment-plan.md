---
title: Risk treatment plan
version: 0.2
status: Approved
owner: CISO
approved_by: Risk owners (fictional), recorded in the acceptance table below
approval_date: 2026-12-06
next_review: 2027-03-08
classification: Public (demonstration only)
---

# Risk treatment plan

## Purpose

This plan sets out how Sable Digital Bank (fictional) treats the risks recorded in the risk register that are rated Medium or above, with the actions, owners and dates. It follows the risk methodology and the response times in the risk appetite statement. Each action is tracked as a GitHub Issue, and the risk owners have recorded their acceptance of the plan, as set out below.

## Summary

| Rating | Risks | Required response time |
|---|---|---|
| Critical (20 to 25) | 1 | 30 days |
| High (10 to 16) | 10 | 90 days |
| Medium (5 to 9) | 2 | 180 days, or accepted with sign-off |

The plan was prepared on 3 December 2026. Critical risks are due by 2 January 2027 and High risks by 3 March 2027.

## Treatment actions

Each action is tracked as a GitHub Issue using the risk treatment template, and is closed only when evidence is attached.

| Risk | Rating | Treatment actions | Annex A controls | Owner | Due | Issue |
|---|---|---|---|---|---|---|
| R-013 Cloud administrator account takeover | Critical (20) | Enforce phishing-resistant MFA on all cloud admin accounts, remove standing admin rights, alert on admin sign-ins from new locations | 5.23, 8.2, 8.5, 8.16 | Head of Technology | 2026-12-31 | #33 |
| R-002 Vulnerable third-party dependency | High (16) | Enable dependency and code scanning on every repository, block merges on critical findings, set patch deadlines (14 days critical, 30 days high) | 5.21, 8.8, 8.28, 8.29 | Head of Engineering | 2027-02-28 | #34 |
| R-007 Fraudulent accounts through weak identity verification | High (16) | Add a second verification check for high-risk sign-ups, monitor onboarding for fraud patterns, review the verification supplier's performance | 5.19, 8.16, 8.26 | Head of Operations | 2027-03-02 | #35 |
| R-001 Developer credentials compromised | High (15) | Enforce MFA for all GitHub members, replace long-lived tokens with short-lived ones, turn on secret scanning with push protection | 5.17, 8.2, 8.4, 8.5 | Head of Engineering | 2027-03-02 | #36 |
| R-004 Ransomware on core banking | High (15) | Test restoration of backups every quarter, keep an offline copy, tighten email filtering and endpoint protection | 5.29, 5.30, 8.7, 8.13 | Head of Technology | 2027-03-02 | #37 |
| R-005 Privileged access misused | High (15) | Move to just-in-time admin access, run quarterly access reviews, log and review all privileged activity | 5.18, 8.2, 8.5, 8.15 | IT Manager | 2027-02-15 | #38 |
| R-010 Keys or secrets leaked | High (15) | Move secrets into a managed vault, scan code and logs for secrets, rotate keys on a fixed schedule | 5.17, 8.4, 8.24 | Head of Engineering | 2027-03-02 | #39 and #52 |
| R-006 Payment gateway outage | High (12) | Agree availability targets with the provider, design a fallback route for critical payments, test failover | 5.22, 5.30, 8.14 | Head of Technology | 2027-03-02 | #40 |
| R-008 Outage from a failed change | High (12) | Require peer review and a tested rollback plan for production changes, use staged releases | 8.29, 8.31, 8.32 | Head of Technology | 2027-03-02 | #41 |
| R-003 Personal information exposed through cloud misconfiguration | High (10) | Apply a secure configuration baseline, scan cloud storage for public access, require encryption | 5.23, 5.34, 8.3, 8.9 | Data Protection Officer | 2027-03-02 | #42 |
| R-011 Late breach notification to the regulator | High (10) | Write a breach notification procedure with decision points, name the decision makers, run a tabletop exercise | 5.24, 5.26, 5.31, 5.34 | Data Protection Officer | 2027-03-02 | #43, #49 and #51 |
| R-009 Lost or stolen laptop | Medium (9) | Confirm full disk encryption on every laptop, enable remote wipe, remind staff of reporting steps | 6.7, 7.9, 8.1 | IT Manager | 2027-02-28 | #44 |
| R-012 Notification service abused for phishing | Medium (6) | Accept, and review the provider's security evidence each year | 5.19, 5.22 | Head of Engineering | 2027-06-30 | #45 |

The findings from the tabletop exercise, F-01 to F-07, are also tracked as Issues and feed these risks.

## Interim exposure

Until each treatment is complete, the risk is outside the appetite. The plan accepts this interim exposure only while the action stays within the response time for its rating, which is 30 days for Critical and 90 days for High. An action that runs past its date needs a written exception, as set out in the risk appetite statement.

## Acceptance by risk owners

The risk owners have reviewed the actions, dates and residual scores in this plan, and accept responsibility for completing them. Each acceptance is conditional on the actions being completed and the residual score being confirmed afterwards. Who may accept the residual risk follows the risk methodology: the risk owner for Low, the head of department for Medium, the CEO for High and the Board for Critical.

The acceptances were recorded on 2026-12-06 in a simulated review. The people named are fictional roles.

| Risk | Owner | Plan accepted by the owner | Residual score | Residual rating | Residual risk accepted by | Status |
|---|---|---|---|---|---|---|
| R-013 | Head of Technology | 2026-12-06 | 8 | Medium | Head of Technology, as head of department | Conditional on the 2026-12-31 actions |
| R-002 | Head of Engineering | 2026-12-06 | 8 | Medium | Head of Engineering, as head of department | Conditional on completion |
| R-007 | Head of Operations | 2026-12-06 | 9 | Medium | Head of Operations, as head of department | Conditional on completion |
| R-001 | Head of Engineering | 2026-12-06 | 8 | Medium | Head of Engineering, as head of department | Conditional on completion |
| R-004 | Head of Technology | 2026-12-06 | 8 | Medium | Head of Technology, as head of department | Conditional on completion |
| R-005 | IT Manager | 2026-12-06 | 8 | Medium | Head of Technology, as the department head of the IT Manager | Conditional on completion |
| R-010 | Head of Engineering | 2026-12-06 | 8 | Medium | Head of Engineering, as head of department | Conditional on completion |
| R-006 | Head of Technology | 2026-12-06 | 6 | Medium | Head of Technology, as head of department | Conditional on completion |
| R-008 | Head of Technology | 2026-12-06 | 6 | Medium | Head of Technology, as head of department | Conditional on completion |
| R-003 | Data Protection Officer | 2026-12-06 | 5 | Medium | CEO, as the Data Protection Officer has no department head | Conditional on completion |
| R-011 | Data Protection Officer | 2026-12-06 | 4 | Low | Data Protection Officer, as risk owner | Conditional on completion |
| R-009 | IT Manager | 2026-12-06 | 4 | Low | IT Manager, as risk owner | Conditional on completion |
| R-012 | Head of Engineering | 2026-12-06 | 6 | Medium | Head of Engineering, as head of department | Accepted. Review by 2027-06-30 |

The Critical risk R-013 is also covered by management review decision D-03, taken by the CEO, and by the decision requested from the Board in the quarterly board report.

## Monitoring

The CISO reviews progress each month and reports overdue actions to the executive. Overdue High or Critical actions need a written exception. The full register is reviewed every quarter, and each owner's acceptance is confirmed again when the action is closed and the residual score is checked.

## Change history

| Version | Change |
|---|---|
| 0.1 | First version |
| 0.2 | Added the Issue links, the interim exposure rule and the record of acceptance by the risk owners. Closes audit finding N-04 |
