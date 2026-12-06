---
title: ISMS roles and responsibilities
version: 0.2
status: Approved
owner: CISO
approved_by: Chief Executive Officer (fictional)
approval_date: 2026-12-05
next_review: 2027-12-01
classification: Public (demonstration only)
---

# ISMS roles and responsibilities

This document sets out who is responsible for what in the Information Security Management System (ISMS) at Sable Digital Bank. The people named are fictional roles created for this demonstration project.

## Roles

| Role | Responsibilities |
|---|---|
| Board | Approves the risk appetite and the information security policy, receives quarterly security reporting and challenges management on risk |
| Chief Executive Officer | Shows leadership commitment, provides the resources the ISMS needs, chairs the management review and approves the supporting policies |
| Chief Information Security Officer (CISO) | Owns the ISMS, the risk methodology, the security strategy and board reporting. Reports to the CEO and has direct access to the Board. Approves security exceptions, other than their own |
| Chief Financial Officer | Owns the financial and accounting records, supports the security budget and confirms retention periods for financial records |
| Head of Technology | Owns the core banking platform, the cloud hosting environment, the recovery objectives and the exit plans for Tier 1 services. Treats the risks assigned to technology |
| Head of Engineering | Owns secure development, the GitHub and pipeline security baseline, software dependencies, secrets management in code and outsourced development |
| IT Manager | Runs identity and access management, staff devices, infrastructure operations, backups, logging and joiner and leaver processing |
| Head of Operations | Owns customer onboarding and the customer support platform, and treats the risks assigned to operations, such as identity fraud |
| Head of People | Runs screening, employment terms, induction, training records, the disciplinary process and the human resources records |
| Data Protection Officer | Oversees compliance with POPIA, advises on privacy risk, runs privacy impact assessments and leads breach notification to the Information Regulator and affected people |
| Legal adviser | Advises on legal and regulatory duties, reviews contracts and operator agreements, and advises on evidence and notification |
| Communications lead | Prepares approved statements for customers and the media during an incident, and supports the CEO as the public spokesperson |
| Procurement | Makes sure that no purchase is completed before supplier due diligence is approved, and keeps the supplier register |
| Security analysts | Triage alerts, investigate events and escalate incidents |
| Incident lead | A person named for each incident, who directs the response, keeps the log and makes containment decisions |
| Risk owners | Accept and manage the risks assigned to them and complete treatment actions by the agreed dates |
| Asset and information owners | Keep the asset record current, decide the classification and who may access it, and help assess risks to the asset |
| Internal auditor | Plans and carries out internal audits independently of the area being audited and reports findings to management |
| All staff and contractors | Follow the security policies, complete training and report security events quickly |

## Responsibility matrix

R means responsible for doing the work, A means accountable for the outcome, C means consulted and I means informed.

| Activity | Board | CEO | CISO | DPO | Head of Technology | Head of Engineering | IT Manager | Head of Operations |
|---|---|---|---|---|---|---|---|---|
| Approve information security policy | A | R | C | C | I | I | I | I |
| Set risk appetite | A | R | C | C | I | I | I | I |
| Run risk assessment and treatment | I | I | A, R | C | R | R | R | R |
| Maintain Statement of Applicability | I | I | A, R | C | C | C | C | I |
| Manage privacy and breach notification | I | I | C | A, R | C | C | C | C |
| Secure development and GitHub controls | I | I | A | C | C | R | C | I |
| Cloud hosting, backup and recovery | I | I | C | C | A, R | C | R | I |
| Access reviews and device management | I | I | A | C | C | C | R | C |
| Incident response | I | I | A, R | R | R | R | R | C |
| Supplier onboarding and review | I | I | A, R | C | R | C | C | R |
| Internal audit programme | I | A | R | C | C | C | C | C |
| Management review | I | A, R | R | C | C | C | C | C |

## Reporting lines

The CISO reports to the CEO for day-to-day matters and has a direct line to the Board for security risk. This protects the independence of security reporting. The Data Protection Officer also has direct access to the CEO and the Board on privacy matters.

## Independence

The internal auditor must not audit their own work. The CISO is accountable for the ISMS but does not approve their own security exceptions. These are escalated to the CEO.

## Change history

| Version | Change |
|---|---|
| 0.1 | First version |
| 0.2 | Added the roles that other documents name as owners: Chief Financial Officer, Head of Technology, Head of Operations, Head of People, Legal adviser, Communications lead, Procurement, Security analysts and Incident lead. Added two columns to the responsibility matrix and a reporting lines section. Closes audit finding N-02 |

## Review

This document is reviewed at least once a year and whenever the organisation structure changes.
