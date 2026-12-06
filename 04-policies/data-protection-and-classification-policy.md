---
title: Data protection and classification policy
version: 0.1
status: Approved
owner: Data Protection Officer
approved_by: Chief Executive Officer (fictional)
approval_date: 2026-12-05
next_review: 2027-12-01
classification: Public (demonstration only)
---

# Data protection and classification policy

## Purpose

This policy makes sure that Sable Digital Bank (fictional) knows what information it holds, protects it according to its value and sensitivity, and handles personal information lawfully. It supports Annex A controls 5.12, 5.13, 5.14, 5.33, 5.34, 8.10, 8.11 and 8.12, and it treats the risks R-003 and R-011 in the risk register.

## Scope

This policy applies to all information, in any form, that the bank creates, receives or holds, and to everyone who handles it, including suppliers who process information on the bank's behalf.

## Classification levels

Every item of information has an owner, who decides its level. When in doubt, the higher level applies.

| Level | Meaning | Examples |
|---|---|---|
| Public | Approved for anyone to see | Marketing material, published reports |
| Internal | For staff and approved partners, with little harm if exposed | Internal procedures, staff directories |
| Confidential | Harmful to the bank or others if exposed | Source code, financial records, contracts, the risk register |
| Restricted | Serious harm if exposed, including legal or regulatory harm | Customer personal information, transaction data, encryption keys, authentication secrets |

## Handling rules by level

| Level | Storage and sharing | Protection | Disposal |
|---|---|---|---|
| Public | No restriction | Integrity checked before publishing | Normal |
| Internal | Approved company systems only | Access for staff and approved partners | Normal deletion |
| Confidential | Approved company systems only, shared only with those who need it | Encrypted in transit and at rest, access logged | Secure deletion |
| Restricted | Named roles only, in approved systems only, never in email, chat or personal devices | Encrypted in transit and at rest, strong authentication, access logged and reviewed, masked wherever possible | Secure deletion with a record |

## Policy statements

### Classification and labelling

1. Every information asset in the asset register carries an owner and a classification.
2. Documents, systems and data stores are labelled with their level in a way that suits the format, such as a header on documents or a tag on storage.
3. Information is reviewed when its sensitivity changes, and the level is changed by the owner.
4. Records are protected from loss, destruction, falsification and unauthorised access for as long as they are kept.

### Handling and transfer

5. Information is handled according to its level, as set out in the table above.
6. Confidential and Restricted information is sent outside the bank only by approved, encrypted methods, to named recipients, and only when there is a business or legal reason.
7. Transfers to suppliers and partners are covered by a written agreement that sets out how the information may be used and protected.
8. Restricted information must not be copied to personal devices, personal email or public tools, including public artificial intelligence tools.
9. Removable media and printed copies of Restricted information are avoided. Where they are needed, they are controlled, labelled and destroyed securely.

### Personal information

10. Personal information is processed only for a lawful, specific purpose, in line with the conditions for lawful processing in POPIA. Only the information needed for that purpose is collected.
11. Customers are told what is collected, why, and who receives it, through a clear privacy notice.
12. Reasonable technical and organisational measures protect personal information against loss, damage and unauthorised access, in line with section 19 of POPIA. The measures follow the risk assessment.
13. Suppliers who process personal information for the bank are bound by a written contract that requires them to protect it and to tell the bank at once of any compromise, in line with sections 20 and 21 of POPIA.
14. A transfer of personal information outside South Africa needs approval from the Data Protection Officer and must meet the conditions in section 72 of POPIA.
15. Requests from people to see, correct or delete their personal information are logged and answered within the time set by law.
16. The Data Protection Officer acts as the bank's Information Officer, or deputy, under POPIA. A security compromise involving personal information is reported and handled under the incident response policy.
17. A privacy impact assessment is done before any new system, supplier or use of personal information that could change the risk.

### Retention and deletion

18. Information is kept only as long as needed for its purpose or as the law requires, in line with section 14 of POPIA. A retention schedule sets the period for each type of record.
19. Retention periods for customer identification and transaction records follow financial sector law and are confirmed with the legal adviser before the schedule is approved.
20. When the retention period ends, information is deleted or de-identified securely, including from backups as they expire. Deletion of Restricted information is recorded.
21. Equipment and storage media are wiped, or destroyed, before they are disposed of or reused.

### Masking and leakage prevention

22. Restricted information is masked, truncated or tokenised wherever the full value is not needed, such as in test data, reports and support screens. Card numbers are shown in full only where the process requires it.
23. Production data is not used for testing unless it has been masked and the CISO has approved.
24. Controls that detect and block unauthorised movement of Confidential and Restricted information, such as email and cloud sharing rules and monitoring of large downloads, are in place and reviewed every quarter.

## Roles and responsibilities

| Role | Responsibility |
|---|---|
| Data Protection Officer | Owns this policy, advises on privacy, runs privacy impact assessments and leads requests and notifications |
| CISO | Sets the technical protection rules and monitors for leakage |
| Information owners | Decide the classification and who may access their information |
| IT Manager | Applies the technical controls, retention settings and secure disposal |
| Head of Engineering | Applies masking and handling rules in applications and test environments |
| Legal adviser | Confirms retention periods and legal duties |
| All staff | Classify and handle information as this policy requires and report mistakes at once |

## Indicators

| Indicator | Target |
|---|---|
| Information assets with an owner and a classification | 100 percent |
| Requests from people answered within the legal time | 100 percent |
| Suppliers handling personal information with a signed agreement | 100 percent |
| Privacy impact assessments done for new uses of personal information | 100 percent |

## Exceptions

An exception is requested in writing, assessed for risk, approved by the CISO and the Data Protection Officer, and given an expiry date of no more than 90 days. The CISO's own exceptions are approved by the CEO.

## Evidence

The asset register, retention schedule, privacy notices, privacy impact assessments, supplier agreements, request logs, deletion records and leakage monitoring reports.

## Related documents

- Information security policy
- Access control policy
- Incident response policy
- Backup and recovery policy
- Supplier security policy (planned)
- Acceptable use policy (planned)
- Regulatory mapping

## Review

This policy is reviewed at least once a year, and after any change in the law, the bank's products or the way it uses personal information.
