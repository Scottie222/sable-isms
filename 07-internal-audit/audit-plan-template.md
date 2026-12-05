---
title: Internal audit plan
version: 0.1
status: Draft
owner: CISO
approved_by:
approval_date:
next_review: 2027-12-01
classification: Public (demonstration only)
---

# Internal audit plan

## Purpose

This plan sets out how Sable Digital Bank (fictional) checks that its ISMS meets ISO/IEC 27001:2022, its own requirements and its legal duties, and that it is working. It supports clause 9.2 and Annex A control 5.35. The audit programme is reviewed by management and the results feed the management review under clause 9.3.

## Audit criteria

Each audit measures the ISMS against the following:

- The requirements of ISO/IEC 27001:2022, clauses 4 to 10
- The Statement of Applicability and the Annex A controls marked as included
- The bank's policies, procedures and risk methodology
- The legal and regulatory requirements in the regulatory mapping

## Approach

The audit programme is risk based. Areas that treat the highest risks, areas that changed recently and areas with earlier findings are audited first. Every area is covered at least once in each three year cycle, and the whole ISMS is covered at least once before certification.

Each audit follows these steps:

1. Prepare: set the scope and criteria, and read the documents
2. Examine: check records, settings and evidence, and talk to the people who do the work
3. Judge: compare what is found with the criteria and rate each finding
4. Report: send a written report to the CISO and the responsible managers
5. Follow up: raise each finding as a GitHub Issue and verify that the action closed it

## Audit programme

| Reference | Area | Clauses and controls | Planned date | Status |
|---|---|---|---|---|
| IA-2026-01 | Documentation and risk management | Clauses 4 to 8 and 10, Annex A 5.1, 5.2, 5.9, 5.31 and 5.37 | 2026-12-05 | Completed, see the audit report |
| IA-2027-01 | Access control and the GitHub environment | Annex A 5.15 to 5.18, 8.2, 8.4, 8.5, 8.15 and 8.32 | 2027-03-15 | Planned |
| IA-2027-02 | Incident management and resilience | Annex A 5.24 to 5.30, 8.13, 8.14 and 6.8 | 2027-05-17 | Planned |
| IA-2027-03 | Supplier management and privacy | Annex A 5.19 to 5.23, 5.34 and 8.30 | 2027-07-12 | Planned |
| IA-2027-04 | Performance evaluation and improvement | Clauses 9 and 10, including the management review | 2027-09-06 | Planned |

## Auditors and independence

Auditors must not audit their own work. In this demonstration project, one person wrote the ISMS and also carried out the audit, so the audit is a simulation. It shows the method, the evidence and the way findings are rated, and it is not independent assurance.

In a real organisation, independence would come from one of these:

- An internal auditor from outside the security team
- An external audit firm, used at least for the audits of the CISO's own area
- A peer exchange with another organisation, under a confidentiality agreement

Auditors need knowledge of ISO/IEC 27001:2022, such as a lead auditor qualification, and a basic understanding of the area they audit.

## Finding ratings

| Rating | Meaning | Response needed |
|---|---|---|
| Major nonconformity | A requirement of the standard is not met, or a control fails completely, so the ISMS cannot achieve its aims | Corrective action plan within 14 days, closed within 60 days |
| Minor nonconformity | A requirement is partly met, or a control works with a clear weakness | Corrective action plan within 30 days, closed within 90 days |
| Observation | Something that could become a nonconformity if left alone | Owner decides and records a response |
| Opportunity for improvement | A way to make a working control better | Owner decides and records a response |

## Evidence rules

- Evidence must be a record, a setting or a direct observation, and not only a statement
- Each finding quotes the requirement, the evidence examined and the gap
- Screenshots and exports are stored in the records folder and listed in its evidence index
- Where the sample is small, the auditor says so, and does not claim more than the evidence shows

## Reporting and follow-up

- An audit report is issued within 10 working days of the audit
- Each finding becomes a GitHub Issue with an owner and a due date, using the audit finding template
- The CISO reports the number and age of open findings to the executive each quarter
- A finding is closed only when the auditor has checked the evidence that the action worked
- The results are an input to the management review, and may change the risk register

## Review

This plan is reviewed at least once a year and after any major change to the ISMS, the business or the regulators.
