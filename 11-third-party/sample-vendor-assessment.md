---
title: Sample supplier assessment, cloud hosting provider
version: 0.1
status: Draft
owner: CISO
approved_by:
approval_date:
next_review: 2027-12-01
classification: Public (demonstration only)
---

# Sample supplier assessment: cloud hosting provider

## Summary

This is a worked example of the third-party risk programme for Sable Digital Bank (fictional). It assesses a fictional supplier, Acme Cloud Hosting (Pty) Ltd, which hosts the bank's production and test environments. The assessment follows the supplier security policy and the due diligence questionnaire. All answers and evidence are invented for this demonstration. It supports Annex A controls 5.19 to 5.23, and relates to the risks R-006, R-008 and R-013 in the risk register.

**Outcome:** approved with conditions. Four conditions must be met before the new contract is signed.

## Supplier details

| Item | Entry |
|---|---|
| Supplier | Acme Cloud Hosting (Pty) Ltd (fictional) |
| Service | Cloud hosting for production and test environments |
| Assets supported | A-001 core banking platform, A-003 customer data store, A-010 cloud hosting environment, A-011 backups |
| Business owner | Head of Technology |
| Data handled | Restricted: customer personal information, transaction data and encryption keys |
| Assessment date | 2026-12-05 |
| Assessor | CISO |
| Reviewers | Data Protection Officer, Legal adviser |

## Tier decision

**Tier 1 Critical.** The supplier hosts the customer data store and the core banking platform, so a failure would stop critical services and a compromise would expose Restricted information. A Tier 1 supplier needs the full questionnaire, an evidence review, contract clauses and an exit plan, and is reviewed every year.

## Questionnaire responses

| # | Question | Supplier response | Evidence seen | Assessment |
|---|---|---|---|---|
| 1 | Certification | ISO/IEC 27001 certified. The scope covers the South African regions and the platform operations team | Certificate valid to 2028-03, statement of applicability summary | Satisfactory |
| 2 | Where is our data stored and processed? | Stored and processed in two South African regions. Remote support staff work from another country | Data location statement | Gap: see finding S-02 |
| 3 | Access to our data | Staff access is limited by role, requires approval and is logged. The bank holds its own encryption keys | Access control summary | Satisfactory |
| 4 | Multi-factor authentication | Required for all supplier staff. Available to the bank but not enforced for the bank's administrators by default | Product documentation | Gap: see finding S-01 |
| 5 | Encryption | Encrypted in transit and at rest. Customer-managed keys are supported | Architecture overview | Satisfactory |
| 6 | Vulnerability and patch management | Critical patches applied within 7 days, monthly reports to customers | Sample patch report | Satisfactory |
| 7 | Independent penetration test | Last tested 8 months ago by an independent firm. Only a summary can be shared | Executive summary | Acceptable, request annual summary |
| 8 | Incident response and breach notification | Customers are told within 72 hours of confirming an incident | Incident response summary | Gap: see finding S-03 |
| 9 | Sub-processors | Three sub-processors, including a support provider based outside South Africa | Sub-processor list | Gap: see finding S-02 |
| 10 | Staff screening and training | Background checks and annual security training for all staff | Policy extract | Satisfactory |
| 11 | Backup, recovery and continuity | Backups in a second South African region. Platform availability target of 99.95 percent. Recovery runbooks tested every year | Service level summary, continuity test summary | Satisfactory |
| 12 | Personal information handling | Acts as an operator under POPIA, and signs an operator agreement | Draft operator agreement | Satisfactory, see conditions |
| 13 | End of contract | Data export in standard formats within 30 days, then secure deletion with a certificate | Exit terms | Satisfactory |

## Findings

| Finding | Rating | Description | Required action | Owner | Due |
|---|---|---|---|---|---|
| S-01 | High | Multi-factor authentication is not enforced by default for the bank's cloud administrator accounts. This relates to risk R-013 | The bank turns on phishing-resistant multi-factor authentication for all cloud administrators before go-live | Head of Technology | Before contract signature |
| S-02 | Medium | Remote support staff outside South Africa may reach Restricted data, and one sub-processor is based abroad | Obtain the Data Protection Officer's approval under the conditions for transfers in POPIA, or restrict support access to South Africa | Data Protection Officer | Before contract signature |
| S-03 | Medium | The 72 hour incident notice is longer than the bank needs to meet its own duties | Negotiate a notice period of 24 hours for incidents that affect the bank's data | Legal adviser | Before contract signature |
| S-04 | Low | Penetration test results are only shared as a summary | Ask for an annual summary and a remediation statement | CISO | At the first annual review |

## Contract checklist

The agreement must contain the clauses required by the supplier security policy.

| Clause | In the draft contract | Status |
|---|---|---|
| Security requirements matching the bank's policies | Yes | Agreed |
| Incident notification within the bank's required time | 72 hours offered | To be negotiated (S-03) |
| Storage and processing in South Africa | Yes, with the exception of remote support | To be resolved (S-02) |
| Use of information limited to the contract | Yes | Agreed |
| Sub-processor list and approval of changes | List provided, no approval right | To be negotiated |
| Right to audit or receive independent reports | Independent reports offered | Agreed |
| Service levels and recovery objectives | 99.95 percent availability, recovery runbooks | Agreed, to be matched to the 4 hour recovery objective |
| Return or deletion of data on exit | Yes | Agreed |
| Operator agreement under POPIA | Draft supplied | To be reviewed by Legal |

## Risk assessment

| Item | Before conditions | After conditions |
|---|---|---|
| Inherent risk from this supplier | High | Medium |
| Concentration risk | A single provider supports all Tier 1 services | Accepted, with a tested exit plan |
| Link to the risk register | R-013 (cloud administrator takeover), R-006, R-008 | R-013 residual score 8 as already recorded |

## Exit plan

The bank keeps a written plan to move its data and services if the supplier failed or the contract ended. The plan covers the export formats, the order of migration, the target provider options and a rough timeline of 90 days. It is tested in outline every year, and the outcome is reported to the CISO.

## Decision

**Approved with conditions.** The conditions are S-01, S-02, S-03 and the sub-processor approval right. The contract may be signed once these are met. The decision is recorded for approval by the CISO and the Head of Technology.

## Review

The assessment is repeated every year, and sooner if the supplier has a serious incident, loses its certification, changes its sub-processors or changes where it stores or handles the bank's data. Next review due: 2027-12-05.
