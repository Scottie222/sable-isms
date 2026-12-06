---
title: Access review procedure
version: 0.1
status: Draft
owner: IT Manager
approved_by:
approval_date:
next_review: 2027-12-01
classification: Public (demonstration only)
---

# Access review procedure

## Purpose

This procedure sets out how Sable Digital Bank (fictional) checks, on a regular basis, that people and systems have only the access they need. It carries out statement 21 of the access control policy and supports Annex A controls 5.15, 5.18, 8.2 and 8.3. It treats the risks R-001, R-005 and R-013 in the risk register.

## Scope

All user accounts, administrator accounts, service accounts and third-party accounts on systems that hold Confidential or Restricted information. This includes the GitHub environment, the cloud hosting environment, the identity service, the customer data store and the payment systems.

## Frequency

| Access reviewed | How often |
|---|---|
| Privileged and administrator access | Every quarter |
| Access to Restricted information, such as customer personal information | Every quarter |
| Service accounts, tokens and keys | Every quarter |
| Third-party and contractor access | Every quarter |
| All other access | Every year |

An extra review is held after a major reorganisation, a security incident or a change of supplier.

## Roles

| Role | Part in the review |
|---|---|
| IT Manager | Runs the review, produces the access lists and makes the approved changes |
| System and data owners | Decide whether each person's access is still needed |
| Line managers | Confirm that access for their team members is still needed |
| CISO | Checks that reviews are done on time, and reports overdue reviews |
| Data Protection Officer | Confirms access to Restricted personal information |

## Steps

1. **Plan.** The IT Manager opens a GitHub Issue for the review, using the access review title format, and sets a deadline of 10 working days.
2. **Collect.** The IT Manager exports the current list of accounts and permissions for each system in scope, with the date of the export. Each list shows the person, the account, the role or group, the last sign-in and the approver of the original request.
3. **Compare.** The IT Manager checks each list against the current staff list from human resources and the supplier register, and marks accounts that have no owner, belong to leavers or have not been used for 90 days.
4. **Review.** Each system or data owner and line manager marks every account as keep, change or remove, with a reason for each decision. An account is kept only when the person still needs it for their work.
5. **Challenge.** The CISO samples at least 10 percent of the decisions, and all decisions about privileged accounts, and sends back any that are not supported by a reason.
6. **Act.** The IT Manager makes the changes within 5 working days, or within 24 hours for a leaver or an account marked as unauthorised. Removed access is confirmed by a second export.
7. **Record.** The IT Manager attaches the exports, the decisions and the confirmation to the Issue and closes it. A summary goes to the CISO.
8. **Report.** The CISO reports the results each quarter in the board report, including the number of accounts removed and any overdue reviews.

## Rules

- No one reviews their own access. A manager above them, or the system owner, decides.
- Accounts that are not reviewed by the deadline are suspended until the review is complete.
- A privileged account that is no longer needed is removed at once, and not left for the next review.
- A finding of unauthorised access is treated as a security event and reported under the incident response policy.

## Evidence and records

Each review leaves these records on its Issue:

| Record | Contents |
|---|---|
| Account exports | List of accounts and permissions for each system, with date |
| Decisions | Keep, change or remove for each account, with reason and decision maker |
| Challenge notes | The CISO's sample, and any decisions that were returned |
| Confirmation | A second export or screenshot that shows the changes were made |
| Summary | Number of accounts reviewed, changed and removed, and the date of completion |

## Indicators

| Indicator | Target |
|---|---|
| Quarterly reviews completed by the deadline | 100 percent |
| Accounts of leavers found at review | 0 |
| Standing administrator accounts found at review | 0 |
| Changes confirmed within 5 working days | 100 percent |

## Related documents

- Access control policy
- Roles and responsibilities
- Risk register and risk treatment plan
- GitHub security baseline
