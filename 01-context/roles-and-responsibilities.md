---
title: ISMS roles and responsibilities
version: 0.1
status: Draft
owner: CISO
approved_by:
approval_date:
next_review: 2027-12-01
classification: Public (demonstration only)
---

# ISMS roles and responsibilities

This document sets out who is responsible for what in the Information Security Management System (ISMS) at Sable Digital Bank. The people named are fictional roles created for this demonstration project.

## Roles

| Role | Responsibilities |
|---|---|
| Board | Approves the risk appetite and the information security policy, receives quarterly security reporting and challenges management on risk |
| Chief Executive Officer | Shows leadership commitment, provides the resources the ISMS needs and chairs the management review |
| Chief Information Security Officer (CISO) | Owns the ISMS, the risk methodology, the security strategy and board reporting, and approves security exceptions |
| Data Protection Officer | Oversees compliance with POPIA, advises on privacy risk, leads breach notification to the Information Regulator and affected people |
| Head of Engineering | Owns secure development, the GitHub and CI/CD security baseline and the fixing of vulnerabilities in code and dependencies |
| IT Manager | Runs identity and access management, staff devices, infrastructure operations, backups and logging |
| Risk owners | Accept and manage the risks assigned to them and complete treatment actions by the agreed dates |
| Internal auditor | Plans and carries out internal audits independently of the area being audited and reports findings to management |
| All staff and contractors | Follow the security policies, complete training and report security events quickly |

## Responsibility matrix

R means responsible for doing the work, A means accountable for the outcome, C means consulted and I means informed.

| Activity | Board | CEO | CISO | DPO | Head of Engineering | IT Manager |
|---|---|---|---|---|---|---|
| Approve information security policy | A | R | C | C | I | I |
| Set risk appetite | A | R | C | C | I | I |
| Run risk assessment and treatment | I | I | A, R | C | R | R |
| Maintain Statement of Applicability | I | I | A, R | C | C | C |
| Manage privacy and breach notification | I | I | C | A, R | C | C |
| Secure development and GitHub controls | I | I | A | C | R | C |
| Access reviews and device management | I | I | A | C | C | R |
| Incident response | I | I | A, R | R | R | R |
| Internal audit programme | I | A | R | C | C | C |
| Management review | I | A, R | R | C | C | C |

## Independence

The internal auditor must not audit their own work. The CISO is accountable for the ISMS but does not approve their own security exceptions. These are escalated to the CEO.

## Review

This document is reviewed at least once a year and whenever the organisation structure changes.
