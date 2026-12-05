---
title: Internal audit report IA-2026-01
version: 0.1
status: Draft
owner: CISO
approved_by:
approval_date:
next_review: 2027-12-01
classification: Public (demonstration only)
---

# Internal audit report IA-2026-01

## Summary

This report records the first internal audit of the ISMS of Sable Digital Bank (fictional). It covers documentation and risk management, and was carried out on 5 December 2026 against ISO/IEC 27001:2022 clauses 4 to 8 and 10, and the Annex A controls 5.1, 5.2, 5.9, 5.31 and 5.37.

The audit was a desk review of the documents and settings in the repository. It is a simulation: the author of the ISMS also carried out the audit, so it is not independent assurance. It shows the method and the way findings are rated and followed up.

**Conclusion:** the design of the ISMS is sound and its documents are in place, but the ISMS is not yet operating. There is 1 major nonconformity, 4 minor nonconformities, 3 observations and 2 opportunities for improvement.

## Audit details

| Item | Entry |
|---|---|
| Reference | IA-2026-01 |
| Date | 2026-12-05 |
| Auditor | CISO (fictional role) |
| Audited area | Documentation and risk management |
| Criteria | ISO/IEC 27001:2022, the Statement of Applicability, the bank's policies and the risk methodology |
| Plan | Internal audit plan, audit programme line IA-2026-01 |

## Evidence examined

- Scope statement, interested parties register, information security policy and roles and responsibilities
- Risk appetite statement, risk methodology, asset register, risk register and risk treatment plan
- Statement of Applicability and its checking script results
- The eight core policies and the GitHub baseline
- Regulatory mapping, the tabletop exercise report and the sample supplier assessment
- Pull request history, branch protection settings and the records folder

## Results by clause

| Clause or control | Requirement | Result |
|---|---|---|
| 4 Context | Scope and interested parties defined | Conforming. Both documents exist with clear content |
| 5.2 Policy | Policy established by top management | Non-conforming: see N-01 |
| 5.3 Roles | Roles and responsibilities assigned and communicated | Partly conforming: see N-02 |
| 6.1.2 Risk assessment | Method defined and results documented | Conforming. Methodology, registers and scoring are consistent |
| 6.1.3 Risk treatment | Treatment plan, controls compared with Annex A, Statement of Applicability, approval by risk owners | Partly conforming: see N-03, N-04 and O-01 |
| 6.2 Objectives | Measurable objectives set | Conforming. The information security policy sets objectives with targets |
| 7.5 Documented information | Created, approved and controlled | Partly conforming: see N-01 and N-05. Version control, pull requests and checks are strong |
| 8.1 Operational planning | Processes planned and controlled | Partly conforming: see N-05 |
| 9.1 and 9.3 Evaluation | Results measured and reviewed | Not yet due: see O-03 |
| 10 Improvement | Corrective action process | Conforming in design. The audit finding template and process exist |
| 5.9 Inventory | Assets listed with owners | Conforming. 20 assets, each with an owner and a classification |
| 5.31 Legal requirements | Requirements identified | Partly conforming: see O-02 |
| 5.37 Operating procedures | Documented and available | Partly conforming: see N-05 |

## Strengths

- Strong document control: every change goes through a pull request, and the main branch is protected and tested
- A clear, consistent risk method, with every risk linked to an asset, controls and an owner
- Response times in the risk register match the risk appetite statement
- The Statement of Applicability is checked by an automated script on every change
- Open and honest recording of decisions and limits, such as the single maintainer approval setting
- Real findings were produced by the tabletop exercise, and they were recorded

## Findings

### Nonconformities

| Ref | Rating | Requirement | Finding and evidence | Corrective action | Owner | Plan due | Close due |
|---|---|---|---|---|---|---|---|
| N-01 | Major | Clauses 5.2 and 7.5.2 | The information security policy and all other documents are in draft. The fields for approver and approval date are blank in every document, so top management has not yet established the policy | Present the policy set to the fictional Board and CEO for approval, record the approver and date in each document, and tag a release | CISO | 2026-12-19 | 2027-02-03 |
| N-02 | Minor | Clause 5.3 | The roles document does not define roles named as owners in the registers and policies: Head of Technology, Head of Operations, Head of People, Chief Financial Officer, Legal adviser, Communications lead and Procurement | Add the missing roles, and check that each owner named in a register is defined | CISO | 2027-01-04 | 2027-03-05 |
| N-03 | Minor | Clauses 6.1.3 and 8.3 | The risk register has an Issue link column, and it is empty for all 13 risks. Treatment actions are not yet tracked as GitHub Issues | Raise an Issue for each treatment action and for each finding from the tabletop exercise, and link them | CISO | 2027-01-04 | 2027-03-05 |
| N-04 | Minor | Clause 6.1.3 (f) | Acceptance of the risk treatment plan and of the residual risks by the risk owners is not recorded. The plan lists role levels and shows the status as pending | Obtain and record the risk owners' approval of the plan and their acceptance of residual risk | CISO and risk owners | 2027-01-04 | 2027-03-05 |
| N-05 | Minor | Clauses 7.5 and 8.1, control 5.37 | The Statement of Applicability points to 11 procedures that do not yet exist: joiner, mover and leaver; access review; vulnerability management; change management; network security; cryptography and key management; endpoint and asset management; physical security; HR screening and terms; awareness and training; contacts and threat intelligence | Write the procedures in order of the risks they treat, starting with access review, change management and vulnerability management | IT Manager and Head of Engineering | 2027-01-04 | 2027-03-05 |

### Observations

| Ref | Requirement | Observation | Owner's response |
|---|---|---|---|
| O-01 | Clause 6.1.3 (d) | The Statement of Applicability records implementation as yes or no. A control that is partly done cannot be shown as such, which hides progress | CISO to decide whether to add an in-progress marker to the workbook |
| O-02 | Control 5.31 | The regulatory mapping records Joint Standard themes only, and the clause numbers are blank. The tabletop exercise also showed that the incident reporting deadline is not known | CISO to take the numbers and deadlines from the official text and record them |
| O-03 | Clauses 9.1 and 9.3 | No measurements have been recorded yet against the security objectives or the key risk indicators, and the first management review has not been held. This is expected at this stage | CISO to record a first set of measurements and hold the management review |

### Opportunities for improvement

| Ref | Opportunity | Owner's response |
|---|---|---|
| OFI-01 | The seven actions from the tabletop exercise, F-01 to F-07, are not yet reflected in the risk register or the risk treatment plan. Linking them would show how the exercise changed the risks | CISO to add them when the Issues are raised under N-03 |
| OFI-02 | Every document has the same review date, 2027-12-01. Staggering the dates, with shorter intervals for high-risk documents, would spread the workload | CISO to adjust the review dates when the documents are approved |

## Corrective action timelines

- A major nonconformity needs a corrective action plan within 14 days and closure within 60 days
- A minor nonconformity needs a corrective action plan within 30 days and closure within 90 days
- Each finding is raised as a GitHub Issue using the audit finding template, with the reference in the title
- Findings are closed only after the auditor has checked the evidence that the action worked

## Limits of this audit

- A desk review of documents and settings. No staff were interviewed and no operating records were sampled, because none exist yet
- Written by the same person who wrote the ISMS, so independence is missing
- Only the areas in the scope of IA-2026-01 were examined

## Distribution and next steps

This report goes to the CISO, the CEO and the responsible managers, and is an input to the first management review. The next audit in the programme is IA-2027-01, on access control and the GitHub environment, planned for 2027-03-15.
