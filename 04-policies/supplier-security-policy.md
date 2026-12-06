---
title: Supplier security policy
version: 0.1
status: Approved
owner: CISO
approved_by: Chief Executive Officer (fictional)
approval_date: 2026-12-05
next_review: 2027-12-01
classification: Public (demonstration only)
---

# Supplier security policy

## Purpose

This policy makes sure that Sable Digital Bank (fictional) understands and controls the information security risks that come from its suppliers, cloud providers and the software it depends on. It supports Annex A controls 5.19, 5.20, 5.21, 5.22, 5.23 and 8.30, and it treats the risks R-002, R-006, R-007, R-012 and R-013 in the risk register.

## Scope

This policy applies to every third party that supplies goods or services to the bank, or that can reach the bank's information or systems. This includes cloud and hosting providers, payment and card services, identity verification, messaging services, software vendors, contractors and outsourced development.

## Supplier tiers

Each supplier is given a tier before it is onboarded, based on what it handles and how much the bank depends on it. The tier sets the level of checking, as described in the third-party risk programme.

| Tier | Criteria | Examples | Checks before onboarding | Review |
|---|---|---|---|---|
| 1 Critical | Handles customer data or supports core banking, or its failure would stop a critical service | Cloud hosting, payment gateway, identity service, identity verification | Full security questionnaire, evidence review, contract clauses and an exit plan | Every year |
| 2 Important | Has access to internal systems or sensitive data, or supports an important service | Customer messaging, corporate email, customer support platform | Security questionnaire and certificate review | Every 2 years |
| 3 Standard | No access to data or systems | Office supplies, general services | Basic check | At renewal |

## Policy statements

### Choosing and onboarding suppliers

1. A supplier must not be used until its tier has been set and its due diligence is complete and approved. Tier 1 suppliers are assessed before onboarding and reviewed every year.
2. The business owner who wants the supplier completes a short request. The security team sets the tier and records the risks in the risk register where they are above the appetite.
3. A supplier that processes personal information is also reviewed by the Data Protection Officer before onboarding.
4. A single supplier that supports a Tier 1 service is treated as a concentration risk, and the plan to reduce it is recorded.

### Contracts

5. Every Tier 1 and Tier 2 supplier signs a written agreement before it receives any bank information or system access.
6. The agreement must state the following, in a way that fits the tier:
   - Security requirements that match this policy and the bank's standards
   - A duty to tell the bank of any incident or compromise that affects it, within the time set by the bank, and in any case in time for the bank to meet its legal duties
   - The location where information is stored and processed, which is South Africa unless the Data Protection Officer approves otherwise
   - Limits on the use of information to what the contract needs, and a duty not to use it to train or improve unrelated products
   - A list of sub-processors, and a duty to ask for approval before adding one
   - The bank's right to audit, or to receive independent audit reports
   - Service levels and recovery objectives that match the bank's backup and recovery policy
   - Return or secure deletion of the bank's information, and help with an orderly exit, when the contract ends
7. A supplier that processes personal information for the bank must have a written operator contract that meets sections 20 and 21 of POPIA.

### Cloud services

8. The bank's responsibilities and the provider's responsibilities are written down for each cloud service, so that no security control falls between them.
9. Cloud accounts are owned by the bank, use the bank's identity service, and have administrator access limited and protected as set out in the access control policy.
10. Each Tier 1 cloud service has an exit plan, which describes how the bank would move its data and services if the provider failed or the contract ended. The plan is tested in outline every year.

### Software and the technology supply chain

11. Open source libraries and third-party packages used in the bank's software are listed, scanned for known weaknesses and kept up to date, in line with the secure development policy.
12. Third-party actions, plug-ins and integrations in the GitHub environment are approved by the Head of Engineering before use and pinned to a fixed version.
13. Software and hardware are obtained from trusted sources, and their integrity is checked where the supplier offers a way to do so.

### Outsourced development

14. Work done by outside developers is covered by a contract that requires them to follow the secure development policy, keep the bank's code in the bank's repositories, and hand over all work.
15. Outsourced work is reviewed by the bank's own staff and tested before release, and contractors receive only the access they need, for a limited time.

### Monitoring and review

16. The business owner checks each supplier's performance against its contract. The security team reviews the supplier's security evidence at the review interval for its tier, and when something changes.
17. Suppliers must tell the bank of significant changes to their service, ownership, locations or sub-processors. The security team reviews each change before it takes effect.
18. A supplier that has a serious incident, loses its certification or breaches its contract is reassessed at once, and the bank decides whether to continue, add controls or exit.
19. The CISO reports to the executive each quarter on Tier 1 suppliers, open supplier risks and overdue reviews.

### Ending a relationship

20. When a supplier relationship ends, access is removed within 24 hours, information is returned or securely deleted, and the supplier confirms this in writing.

## Roles and responsibilities

| Role | Responsibility |
|---|---|
| CISO | Owns this policy, sets tiers, reviews supplier security evidence and reports on supplier risk |
| Business owner | Requests the supplier, manages the relationship and checks performance |
| Data Protection Officer | Reviews suppliers that handle personal information and approves transfers abroad |
| Head of Engineering | Approves software dependencies, integrations and outsourced development |
| Head of Technology | Owns the exit plans and recovery arrangements for Tier 1 services |
| Legal adviser | Reviews contracts and the required clauses |
| Procurement | Makes sure no purchase is completed before due diligence is approved |

## Indicators

| Indicator | Target |
|---|---|
| Tier 1 suppliers assessed before onboarding | 100 percent |
| Tier 1 suppliers with a current assessment | 100 percent |
| Tier 1 and Tier 2 suppliers with a signed security agreement | 100 percent |
| Supplier incidents reported to the bank within the contract time | 100 percent |

## Exceptions

An exception is requested in writing, assessed for risk, approved by the CISO and given an expiry date of no more than 90 days. The CISO's own exceptions are approved by the CEO.

## Evidence

The supplier register with tiers, due diligence records, completed questionnaires, certificates and audit reports, signed agreements and operator contracts, exit plans, review records and quarterly reports.

## Related documents

- Information security policy
- Access control policy
- Data protection and classification policy
- Backup and recovery policy
- Third-party risk programme and due diligence questionnaire
- Risk register and risk treatment plan

## Review

This policy is reviewed at least once a year, and after any serious supplier incident or change in the bank's critical suppliers.
