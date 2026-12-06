---
title: Backup and recovery policy
version: 0.1
status: Approved
owner: IT Manager
approved_by: Chief Executive Officer (fictional)
approval_date: 2026-12-05
next_review: 2027-12-01
classification: Public (demonstration only)
---

# Backup and recovery policy

## Purpose

This policy makes sure that Sable Digital Bank (fictional) can restore its information and services after a loss, attack or failure, within the times the business can accept. It supports Annex A controls 5.29, 5.30, 8.13 and 8.14, and it treats the risks R-004, R-006 and R-008 in the risk register.

## Scope

This policy applies to all systems, applications and data in the ISMS scope, including the core banking platform, the customer data store, the cloud hosting environment, source code and pipelines, and the systems run by suppliers on the bank's behalf.

## Recovery objectives

The recovery time objective is how long a service may be down. The recovery point objective is how much recent data may be lost. The Board accepted a recovery time of 4 hours for core banking services in the risk appetite statement.

| Tier | Services | Recovery time objective | Recovery point objective |
|---|---|---|---|
| 1 | Core banking platform, payment processing, customer data store, identity service | 4 hours | 15 minutes |
| 2 | Mobile banking app, onboarding, customer notifications, security monitoring | 8 hours | 4 hours |
| 3 | Corporate email, support platform, human resources and finance systems | 24 hours | 24 hours |
| 4 | Other internal systems | 72 hours | 24 hours |

## Policy statements

### Backups

1. Every system and data store in Tiers 1 to 3 is backed up automatically, at a frequency that meets its recovery point objective.
2. Backups are encrypted, in transit and at rest, using keys that are kept apart from the backed up systems.
3. At least one copy of each backup is kept offline or in immutable storage, so that an attacker or a faulty process cannot change or delete it.
4. Backups are kept in a second location, in a different failure zone from the production systems, and within a South African region unless the Data Protection Officer approves otherwise.
5. Source code, pipeline definitions and infrastructure definitions are backed up outside the platform where they are hosted.
6. Retention periods follow the data protection and classification policy. Backups are deleted when the retention period ends, in line with the information deletion requirements.
7. Access to backups and to the backup tools is limited to named administrators, uses multi-factor authentication, and is logged.

### Testing

8. A restore test is performed every quarter on a sample of Tier 1 and Tier 2 systems, and every year on all Tier 1 services. The results are recorded, including the time taken and any problems.
9. A full recovery exercise for the core banking platform is carried out every year, and its result is compared with the recovery time objective.
10. A failed restore test is treated as an incident, and a corrective action is raised as a GitHub Issue with an owner and a due date.

### Availability and redundancy

11. Tier 1 services are designed with redundancy, so that the failure of one component or one failure zone does not stop the service.
12. Failover arrangements are tested at least once a year.
13. Single points of failure in Tier 1 services are listed in the risk register and treated.

### Continuity and recovery

14. Each Tier 1 and Tier 2 service has a documented recovery procedure, including the order of recovery, the people responsible and the checks that confirm the service is safe to return.
15. Security controls remain in force during recovery. Restored systems are checked for malware and for unauthorised changes before they return to service.
16. Recovery procedures can be used when the normal systems are unavailable, and a copy is kept offline.
17. Suppliers that run Tier 1 or Tier 2 services must show that they can meet the recovery objectives, and this is reviewed as part of supplier assurance.

## Roles and responsibilities

| Role | Responsibility |
|---|---|
| IT Manager | Owns this policy, runs backups and restore tests, and keeps the recovery procedures current |
| Head of Technology | Owns the recovery objectives for core services and approves recovery designs |
| Head of Engineering | Backs up and recovers code, pipelines and application data |
| CISO | Checks that tests are done, reports results and handles exceptions |
| Service owners | Confirm the recovery objectives for their services and take part in tests |
| Data Protection Officer | Approves the location and retention of backups that hold personal information |

## Indicators

| Indicator | Target |
|---|---|
| Quarterly restore tests completed on time | 100 percent |
| Restore tests that meet their recovery time objective | 100 percent |
| Tier 1 backups completed successfully | 99 percent |
| Annual core banking recovery exercise completed | Yes |

## Exceptions

An exception is requested in writing, assessed for risk, approved by the CISO and given an expiry date of no more than 90 days. The CISO's own exceptions are approved by the CEO.

## Evidence

Backup job reports, restore test records, recovery exercise reports, offline copy records, failover test results and supplier assurance records.

## Related documents

- Information security policy
- Incident response policy
- Access control policy
- Risk register and risk treatment plan
- Data protection and classification policy (planned)

## Review

This policy is reviewed at least once a year, and after any major outage, failed restore test or change to the systems it covers.
