---
title: Incident response policy
version: 0.1
status: Approved
owner: CISO
approved_by: Chief Executive Officer (fictional)
approval_date: 2026-12-05
next_review: 2027-12-01
classification: Public (demonstration only)
---

# Incident response policy

## Purpose

This policy makes sure that Sable Digital Bank (fictional) can detect, assess, contain and learn from information security incidents quickly and in a controlled way. It supports Annex A controls 5.5, 5.24, 5.25, 5.26, 5.27, 5.28, 5.29 and 6.8, and it treats the risks R-001, R-004, R-010, R-011 and R-013 in the risk register.

## Scope

This policy applies to all staff, contractors and third parties, and to every system, service and data store in the ISMS scope, including services run by suppliers on the bank's behalf.

## Definitions

- **Security event:** anything that might affect the confidentiality, integrity or availability of information, such as a suspicious email or an unusual sign-in.
- **Security incident:** an event that has been assessed and confirmed as harmful, or likely to become harmful.
- **Security compromise:** an incident in which personal information may have been accessed or acquired by an unauthorised person.

## Policy statements

### Preparation

1. The bank keeps an incident response plan, a named incident response team and an on-call contact list that is tested every year.
2. Logging and monitoring are in place so that incidents can be detected, in line with the logging and monitoring policy.
3. Contact details for the regulators, the cloud provider, key suppliers, legal advisers and law enforcement are kept up to date and available when systems are down.
4. A tabletop exercise is run at least once a year, and the lessons learned are recorded and followed up.

### Reporting events

5. Everyone must report a suspected security event immediately, and in any case within 1 hour of noticing it, using the security reporting channel.
6. Nobody is punished for reporting an event in good faith, including a mistake they made themselves.
7. Suppliers must report incidents that affect the bank to the bank within the time set in their contract.

### Assessment and classification

8. Every reported event is logged, assessed by the security team and classified within 4 hours using the severity table below.
9. The classification is reviewed as facts emerge, and raised if the impact grows.

| Severity | Description | Examples | Response |
|---|---|---|---|
| Critical | Serious harm to customers, money or the licence | Ransomware on core banking, cloud administrator takeover, confirmed leak of customer data | Incident team starts at once, CEO and CISO informed within 1 hour |
| High | Significant harm, contained to part of the business | Compromised privileged account, leaked keys, major supplier breach | Incident team starts within 1 hour, executive informed within 4 hours |
| Medium | Limited harm, easily contained | Single compromised staff account, malware on one laptop | Handled by the security team, reported in the weekly summary |
| Low | No real harm | Blocked phishing email, failed sign-in attempts | Logged and monitored |

### Response

10. Each incident has a named incident lead, a written log of decisions and actions, and a record of times.
11. The first priority is to stop the harm from spreading, then to remove the cause, restore services and confirm they are safe.
12. Containment actions, such as disabling accounts, revoking keys or isolating systems, may be taken by the incident lead without waiting for approval when delay would increase harm. They are recorded and reviewed afterwards.
13. Evidence is preserved before systems are changed where possible. Logs, disk images and messages are copied, labelled with the time, date and handler, and kept in a restricted location so that they can be used in a legal or regulatory process.
14. Restoration uses clean, tested backups, and the restored systems are checked before they return to service.

### Notification and communication

15. The Data Protection Officer is informed at once when personal information may be involved. The Information Regulator and the people affected must be notified as soon as reasonably possible after the compromise is discovered, in line with section 22 of POPIA. The notice follows the content the Regulator asks for.
16. Where a financial sector regulator requires reporting of a significant cyber incident, the CISO reports it within the timeline set in that regulator's requirements. These timelines are confirmed from the official text and recorded in the regulatory mapping.
17. Card schemes, partner banks and other contracted parties are informed as their agreements require.
18. Only the CEO or a person named by the CEO speaks to customers, the media and the public. Staff must not discuss incidents outside the response team.
19. The Board is told of every Critical incident within 24 hours and receives a summary of all incidents each quarter.

### Learning

20. A review is held within 10 working days of closing every High or Critical incident. It records the timeline, root cause, what worked, what did not, and the actions to improve.
21. Actions from reviews are tracked as GitHub Issues with an owner and a due date, and are reported in the risk register where they change a risk.
22. Incident data feeds the key risk indicators, the threat picture and the training programme.

### Continuity

23. Where an incident disrupts services, the bank follows the backup and recovery policy and keeps security controls in place while recovering.

## Roles and responsibilities

| Role | Responsibility |
|---|---|
| CISO | Owns this policy, leads the response to High and Critical incidents and reports to the executive and the Board |
| Incident lead | Directs the response, keeps the log and makes containment decisions |
| IT Manager | Carries out technical containment, recovery and evidence preservation |
| Head of Engineering | Responds to incidents in applications, code and pipelines |
| Data Protection Officer | Assesses personal information impact and leads notifications under POPIA |
| CEO | Approves public communication and leads crisis decisions |
| Legal adviser | Advises on regulatory duties, evidence and contracts |
| All staff | Report events at once and follow instructions from the incident team |

## Indicators

| Indicator | Target |
|---|---|
| Events classified within 4 hours | 95 percent |
| Critical incidents with the Board informed within 24 hours | 100 percent |
| Post-incident reviews held within 10 working days | 100 percent |
| Annual tabletop exercise completed | Yes |

## Exceptions

An exception is requested in writing, assessed for risk, approved by the CISO and given an expiry date of no more than 90 days. The CISO's own exceptions are approved by the CEO.

## Evidence

The incident log, incident reports, classification records, notification records, post-incident review reports, tabletop exercise reports and contact list test results.

## Related documents

- Information security policy
- Access control policy
- Risk register and risk treatment plan
- Tabletop exercise template
- Regulatory mapping
- Backup and recovery policy (planned)
- Logging and monitoring policy (planned)

## Review

This policy is reviewed at least once a year, and after any High or Critical incident.
