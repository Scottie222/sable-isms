---
title: Change management procedure
version: 0.1
status: Draft
owner: Head of Technology
approved_by:
approval_date:
next_review: 2027-12-01
classification: Public (demonstration only)
---

# Change management procedure

## Purpose

This procedure sets out how Sable Digital Bank (fictional) plans, approves, tests and records changes to its systems, so that changes do not cause outages or weaken security. It supports Annex A controls 8.9, 8.19, 8.31 and 8.32, and it treats the risk R-008 in the risk register. It works together with the secure development policy.

## Scope

Any change to production systems, cloud configuration, network and access settings, security tools, pipelines and the documents of the ISMS. This includes changes made by suppliers on the bank's behalf.

## Types of change

| Type | Description | Examples | Approval |
|---|---|---|---|
| Standard | Low risk, repeatable and pre-approved | Routine software updates, adding a user to a group, rotating a key on schedule | Pre-approved, recorded after the change |
| Normal | Needs assessment and approval before it is made | New feature release, change to a firewall rule, new integration | Change owner and the system owner. The CISO also approves changes that affect security controls |
| Emergency | Needed at once to stop or prevent serious harm | Fixing an actively exploited weakness, restoring a failed service | Incident lead or Head of Technology, reviewed after the change |

## Roles

| Role | Part in the change |
|---|---|
| Change owner | The person who asks for the change, describes it and makes sure it is tested |
| System owner | Decides whether the change may go ahead |
| Reviewer | A second person, who is not the author, who checks the work |
| CISO | Reviews changes that touch security controls, access, logging or data protection |
| Head of Technology | Approves emergency changes and chairs the review of failed changes |

## Steps for a normal change

1. **Request.** The change owner opens a pull request for changes to code, configuration files or documents, or a GitHub Issue for other changes. It states what will change, why, which systems are affected and the date.
2. **Assess.** The change owner assesses the risk to security, availability and customers, and notes the controls from Annex A that are affected. High-risk changes are listed for the CISO.
3. **Plan.** The change owner writes the steps, the test plan and a rollback plan. The rollback plan says how to return to the earlier state, and who decides to do so.
4. **Review.** A reviewer who is not the author checks the change. Changes to the main branch need a pull request with the required automated checks passing.
5. **Test.** The change is tested in a test environment that is separate from production, using masked or made-up data. Security tests, such as dependency and code scanning, are run, and critical findings must be fixed before release.
6. **Approve.** The system owner approves the change, and the CISO approves it where security controls are affected.
7. **Release.** The change is released at an agreed time, in stages where possible, by someone with the right access. Changes avoid peak customer hours and are not made without support staff on hand.
8. **Confirm.** The change owner checks that the system works as expected, and that logging and monitoring are still on.
9. **Close.** The change owner records the result, updates the asset register or documents if needed, and closes the pull request or Issue.

## Emergency changes

1. The incident lead or the Head of Technology authorises the change by message, and the time and reason are recorded.
2. The change is made with the smallest scope that solves the problem.
3. A full record is written within 1 working day, and the change is reviewed within 5 working days. Anything that was skipped is fixed afterwards.

## Failed changes

A change that fails, is rolled back or causes an outage is reviewed within 10 working days. The review records what happened, the cause and what will be done to prevent it. Actions are tracked as GitHub Issues.

## Rules

- No one approves their own change.
- Production data is not used for testing without masking and the CISO's approval.
- Changes to access rights follow the access control policy.
- Changes to the main branch of the repository follow the branch protection rules, with no exceptions.
- Supplier changes that could affect the bank are reviewed by the security team before they take effect.

## Evidence and records

| Record | Contents |
|---|---|
| Pull request or Issue | Description, risk assessment, rollback plan, reviewer and approver |
| Test results | Output of tests and security scans |
| Release record | Date, time, person and result of the release |
| Failed change review | Timeline, cause and actions |

## Indicators

| Indicator | Target |
|---|---|
| Changes released with a recorded approval | 100 percent |
| Changes that needed to be rolled back | Under 5 percent |
| Emergency changes reviewed within 5 working days | 100 percent |
| Production changes without a recorded rollback plan | 0 |

## Related documents

- Secure development policy
- Access control policy
- GitHub security baseline
- Risk register and risk treatment plan
