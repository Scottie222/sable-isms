---
title: Management review minutes, 2026-12-05
version: 0.1
status: Draft
owner: CISO
approved_by:
approval_date:
next_review: 2027-12-01
classification: Public (demonstration only)
---

# Management review minutes, 2026-12-05

## Meeting details

| Item | Entry |
|---|---|
| Date | 2026-12-05 |
| Meeting | First management review of the ISMS, clause 9.3 of ISO/IEC 27001:2022 |
| Chair | CEO (fictional role) |
| Attendees | CEO, CISO, Head of Technology, Head of Engineering, IT Manager, Data Protection Officer, Head of Operations (all fictional roles) |
| Apologies | None |
| Secretary | CISO |

This is a simulated meeting for the demonstration project of Sable Digital Bank (fictional). The people named are fictional roles, and the decisions show how the review would work in a real organisation.

## Inputs reviewed

### Status of actions from earlier reviews

This is the first management review, so there are no earlier actions.

### Changes in external and internal issues

- The Joint Standard on Cybersecurity and Cyber Resilience applies to the bank. The clause numbers and the incident reporting deadline are still to be taken from the official text
- The bank plans to move its Tier 1 services to a new cloud hosting provider. The supplier assessment is complete, with conditions to meet before contract signature
- The ISMS was built in six weeks, and most documents are drafts that have not yet been approved

### Changes in the needs and expectations of interested parties

No change has been received. The regulators remain the interested parties with the most influence, and the register of interested parties is current.

### Performance of the ISMS

**Nonconformities and corrective actions:** the internal audit IA-2026-01 found 1 major nonconformity, 4 minor nonconformities, 3 observations and 2 opportunities for improvement. No corrective action has yet been raised as a GitHub Issue.

**Monitoring and measurement results:** no measurements have been recorded yet against the security objectives or the key risk indicators. A first set will be recorded before the next review.

**Audit results:** the tabletop exercise on a leaked GitHub token produced seven findings, F-01 to F-07, of which 3 are rated High. The internal audit programme for 2027 is planned.

**Fulfilment of the security objectives:**

| Objective | Target | Current position |
|---|---|---|
| Critical vulnerabilities older than 14 days | 0 | Not yet measured. Dependency scanning and alerts are switched on |
| Privileged accounts protected by MFA | 100 percent | Not yet measured. Required by the access control policy |
| Staff who completed security awareness training | 95 percent | No training has been delivered yet |
| Significant incidents reported to the executive within 1 hour | 100 percent | No incidents yet. Escalation tested in the tabletop exercise |
| Regulatory reports submitted within required deadlines | 100 percent | Deadlines not yet confirmed from the official text |

### Feedback from interested parties

No feedback has been received.

### Results of risk assessment and status of risk treatment

The risk register holds 13 risks: 1 Critical, 10 High and 2 Medium. The Critical risk is R-013, a takeover of a cloud administrator account, with a treatment due date of 2026-12-31. The treatment plan is written, with owners and due dates, but none of the actions has yet been tracked as a GitHub Issue, and the risk owners have not yet recorded their acceptance of the plan.

### Opportunities for continual improvement

- Link the tabletop findings to the risk register
- Stagger the review dates of the documents
- Add an in-progress marker to the Statement of Applicability

## Discussion

The meeting agreed that the design of the ISMS is sound and that the documents are in place. The main weakness is that the ISMS is not yet operating: documents are not approved, treatment actions are not tracked and no measurements exist. The Critical risk R-013 was discussed at length, and the meeting agreed that multi-factor authentication for cloud administrators, which is also a condition of the new hosting contract, must be in place before the end of the month.

## Decisions and outputs

| Ref | Decision | Owner | Due |
|---|---|---|---|
| D-01 | Approve the policy set as it stands at release v0.5, covering the scope statement, interested parties register, information security policy, roles and responsibilities, risk appetite statement, risk methodology and the eight core policies. Approval is conditional on the roles document being completed (finding N-02). The approver and date will be recorded in each document, and the approved set will be tagged as release v1.0 | CEO | 2026-12-19 |
| D-02 | Accept the audit report IA-2026-01 and its corrective action plan. Each finding will be raised as a GitHub Issue | CISO | 2027-01-04 |
| D-03 | Confirm that risk R-013 must be treated by 2026-12-31. Phishing-resistant multi-factor authentication for all cloud administrators, and removal of standing administrator rights, are the minimum. The Head of Technology will report progress each week | Head of Technology | 2026-12-31 |
| D-04 | Raise a GitHub Issue for each treatment action in the risk treatment plan and each finding from the tabletop exercise, and link them in the risk register | CISO | 2027-01-04 |
| D-05 | Confirm the security objectives and indicators. The first set of measurements will be recorded before the next review | CISO | 2027-03-08 |
| D-06 | Take the regulatory incident reporting deadline and the Joint Standard clause numbers from the official text, and record them in the regulatory mapping and the incident response policy | CISO | 2027-01-04 |
| D-07 | Present a security budget and roadmap to the Board for the next financial year, including the resources needed for the actions above | CISO | 2027-01-18 |
| D-08 | Hold the next management review in the first quarter, and every quarter after that | CISO | 2027-03-08 |

## Resources

The meeting noted that the corrective actions and the treatment plan need engineering and operations time in the first quarter, and asked the CISO to include this in the budget request under D-07.

## Changes to the ISMS

No change to the scope, the policy or the risk methodology was needed. The meeting noted that the audit findings may lead to new procedures, and that these will be approved under the normal change process.

## Next meeting

The next management review will be held on 2027-03-08.
