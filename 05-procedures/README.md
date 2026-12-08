# Procedures

Procedures describe how work is done. They sit under the policies in the policies folder, and each one carries out a part of a policy in steps that a person can follow and an auditor can check.

This index lists the 11 procedures that the Statement of Applicability refers to. It is the plan for closing internal audit finding N-05 (IA-2026-01). The first three were written on 2026-12-06 because they treat the highest risks. The other eight are scheduled in order of the risks they treat, and all fall before the closing date of 2027-03-05.

## Procedure index

| # | Procedure | Owner | Supports | Risks treated | Status | Due |
|---|---|---|---|---|---|---|
| 1 | access-review-procedure.md | IT Manager | Access control policy, controls 5.15, 5.18, 8.2, 8.3 | R-001, R-005, R-013 | Written, draft | Done |
| 2 | change-management-procedure.md | Head of Technology | Secure development policy, controls 8.9, 8.19, 8.31, 8.32 | R-008 | Written, draft | Done |
| 3 | vulnerability-management-procedure.md | Head of Engineering | Secure development policy, controls 8.8, 8.28, 8.29 | R-002 | Written, draft | Done |
| 4 | joiner-mover-leaver-procedure.md | IT Manager | Access control policy, controls 5.11, 5.16, 5.18, 6.5 | R-001, R-005 | Scheduled | 2027-01-18 |
| 5 | endpoint-and-asset-management-procedure.md | IT Manager | Acceptable use policy, controls 7.13, 7.14, 8.1, 8.7 | R-009 | Scheduled | 2027-01-25 |
| 6 | cryptography-and-key-management-procedure.md | Head of Engineering | Access control policy, controls 8.24 | R-010 | Scheduled | 2027-02-01 |
| 7 | contacts-and-threat-intelligence-procedure.md | CISO | Incident response policy, controls 5.5, 5.6, 5.7 | R-011 and tabletop finding F-05 | Scheduled | 2027-02-08 |
| 8 | network-security-procedure.md | IT Manager | Logging and monitoring policy, controls 8.20, 8.21, 8.22, 8.23 | R-013 | Scheduled | 2027-02-15 |
| 9 | hr-screening-and-terms-procedure.md | Head of People | Acceptable use policy, controls 6.1, 6.2, 6.4, 6.6 | R-005 | Scheduled | 2027-02-22 |
| 10 | awareness-and-training-procedure.md | Head of People | Acceptable use policy, control 6.3 | R-001, R-007, R-009 | Scheduled | 2027-02-26 |
| 11 | physical-security-procedure.md | IT Manager | Acceptable use policy, controls 7.1 to 7.8 | R-009 | Scheduled | 2027-03-02 |

The Statement of Applicability marks each procedure that does not exist yet with the word planned.

## What every procedure must contain

- Front matter with a version, status, owner, approver, approval date and review date
- A purpose that names the policy and controls it supports, and the risks it treats
- A scope
- Roles, with a named owner for each step
- Numbered steps that a person can follow
- Rules and exceptions
- Records that prove the procedure was followed
- Indicators with targets
- Related documents

## How a procedure is approved

1. The owner writes the procedure and opens a pull request.
2. The CISO and the owner of the matching policy review it.
3. The checks must pass before the pull request is merged.
4. The first full set of procedures is approved at the next management review, on 2027-03-08, and the approver and date are recorded in each document.
5. Until then, a procedure is a draft that guides the work but is not counted as approved.

## Tracking

- The plan above is tracked under Issue #48, which stays open until all 11 procedures exist and have been approved
- Each procedure is checked at the audit IA-2027-01 on access control and at the audits that follow in the programme
- A procedure that misses its date needs a written reason and a new date, approved by the CISO
