---
title: Access control policy
version: 0.1
status: Approved
owner: CISO
approved_by: Chief Executive Officer (fictional)
approval_date: 2026-12-05
next_review: 2027-12-01
classification: Public (demonstration only)
---

# Access control policy

## Purpose

This policy makes sure that only the right people, and the right systems, can reach the information and services of Sable Digital Bank (fictional), and only to the extent their work needs. It supports Annex A controls 5.3, 5.15, 5.16, 5.17, 5.18, 8.2, 8.3, 8.5 and 8.18, and it treats the risks R-001, R-005, R-010 and R-013 in the risk register.

## Scope

This policy applies to all staff, contractors and third parties, and to every system, application and data store in the ISMS scope, including the GitHub environment, the cloud hosting environment and the customer data store.

## Principles

- Access is given on a need-to-know basis and with the least privilege that lets the person do their job.
- Access is denied unless it has been approved.
- Every action can be traced to one person or one owned system account.

## Policy statements

### Identities

1. Every person has a unique identity. Shared accounts are not allowed.
2. Every service account and automation identity has a named owner, a stated purpose and an expiry or review date.
3. Identities are created from the human resources record and removed when it ends.

### Requesting and approving access

4. Access is requested in writing and approved by the owner of the system or data. The approval is kept as a record.
5. Access to Restricted information, such as customer personal information, is limited to named roles and approved by the Data Protection Officer.
6. One person must not request, approve and make the same privileged access change. A second person approves it.

### Authentication

7. Multi-factor authentication is required for all staff on every system that holds Confidential or Restricted information, and for all remote access.
8. Privileged and cloud administrator accounts must use phishing-resistant multi-factor authentication.
9. Passwords must be at least 14 characters, unique to the system, kept in an approved password manager and checked against known breached passwords. Passwords are changed when there is a suspected compromise, not on a fixed timetable.
10. Secrets, keys and tokens must not be stored in code, tickets or chat. They are kept in an approved vault, issued with a short life where the system allows, and rotated on a schedule.
11. Screens lock after at most 10 minutes of inactivity. Accounts lock after repeated failed sign-in attempts.

### Privileged access

12. Administrators use separate administrator accounts, and not their daily accounts, for privileged work.
13. Standing administrator rights are not allowed. Privileged access is granted just in time, for a limited period, with a recorded reason.
14. The GitHub organisation has no more than 3 owners, each named and protected by multi-factor authentication.
15. Privileged utilities that can bypass controls are restricted to approved administrators and their use is logged.
16. Emergency access accounts are sealed, trigger an alert when used, and every use is reviewed within 1 working day.

### Joiners, movers and leavers

17. New starters receive access based on their role, and nothing more, on or after their start date.
18. When someone changes role, the access that no longer fits is removed within 5 working days.
19. When someone leaves, all access is removed within 24 hours of the end of their employment or contract, and sooner for a dismissal.
20. Third parties receive time-limited access, sponsored by an employee, under a signed supplier agreement. The access ends with the contract.

### Review and monitoring

21. Privileged access and access to Restricted information are reviewed every quarter. All other access is reviewed every year. Each review is recorded, with changes made as a result.
22. Access events, including sign-ins, privileged actions and failed attempts, are logged and reviewed in line with the logging and monitoring policy.

## Roles and responsibilities

| Role | Responsibility |
|---|---|
| CISO | Owns this policy, reports exceptions and indicators to the executive |
| IT Manager | Runs identity management, multi-factor authentication, joiner and leaver processing and access reviews |
| Head of Engineering | Applies this policy to GitHub, pipelines and cloud access for engineers |
| System and data owners | Approve access and take part in reviews |
| Data Protection Officer | Approves access to Restricted personal information |
| Line managers | Request access for their teams and confirm it is still needed |
| All staff | Protect their credentials and report suspected misuse |

## Indicators

| Indicator | Target |
|---|---|
| Privileged accounts without multi-factor authentication | 0 |
| Leavers whose access was removed within 24 hours | 100 percent |
| Quarterly access reviews completed on time | 100 percent |
| Standing administrator accounts | 0 |

## Exceptions

An exception is requested in writing, assessed for risk, approved by the CISO and given an expiry date of no more than 90 days. The CISO's own exceptions are approved by the CEO.

## Evidence

Access request and approval records, multi-factor authentication coverage reports, access review records, leaver checklists, privileged access logs and the GitHub baseline settings.

## Related documents

- Information security policy
- Roles and responsibilities
- GitHub security baseline
- Risk register and risk treatment plan
- Joiner, mover and leaver procedure (planned)
- Access review procedure (planned)

## Review

This policy is reviewed at least once a year, and after any significant incident or change to the systems it covers.
