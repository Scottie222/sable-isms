---
title: ISMS scope statement
version: 0.1
status: Approved
owner: CISO
approved_by: Chief Executive Officer (fictional)
approval_date: 2026-12-05
next_review: 2027-12-01
classification: Public (demonstration only)
---

# ISMS scope statement

## Organisation

Sable Digital Bank (Pty) Ltd is a fictional South African digital bank, created for this demonstration project. It serves retail and small business customers through a mobile app and offers transaction accounts, savings and card payments. It has about 120 staff, with an office in Johannesburg and many people working remotely.

## Scope

The ISMS covers the design, development, operation and support of the bank's digital banking services, including:

- Core banking platform and mobile banking application
- Software development on GitHub, including source code, CI/CD pipelines and dependencies
- Customer and transaction data processed by those services
- Staff, contractors and third parties with access to the above
- Offices in Johannesburg and remote working

## Out of scope (with justification)

- Card scheme and payment network infrastructure, which is operated and secured by the schemes themselves. Sable Digital Bank manages this risk through supplier assurance and contract terms.
- Customers' own phones, computers and home networks, which the bank does not control. The bank reduces this risk through app security controls and customer security guidance.
- The marketing website content, which holds no customer data and is not connected to banking systems.

## Interfaces and dependencies

- A cloud hosting provider, with production services running in a South African region
- Card schemes and payment networks that process card transactions
- Regulators, including the Prudential Authority and the Information Regulator
- Key suppliers: an identity verification provider for onboarding customers, GitHub for source code and pipelines, and a messaging provider for customer notifications

## Applicable requirements

ISO/IEC 27001:2022, POPIA, the Joint Standard on Cybersecurity and Cyber Resilience, PCI DSS and contractual obligations to partner banks.
