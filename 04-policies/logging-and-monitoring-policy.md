---
title: Logging and monitoring policy
version: 0.1
status: Approved
owner: CISO
approved_by: Chief Executive Officer (fictional)
approval_date: 2026-12-05
next_review: 2027-12-01
classification: Public (demonstration only)
---

# Logging and monitoring policy

## Purpose

This policy makes sure that Sable Digital Bank (fictional) records what happens on its systems and watches for signs of misuse, so that incidents are found early and can be investigated. It supports Annex A controls 8.6, 8.15, 8.16 and 8.17, and it treats the risks R-001, R-005, R-010 and R-013 in the risk register.

## Scope

This policy applies to all systems, applications, cloud services and devices in the ISMS scope, including the GitHub environment, the identity service, the cloud hosting environment, the payment gateway and staff laptops.

## Policy statements

### What is logged

1. Systems that hold Confidential or Restricted information, and all systems that face the internet, must produce logs.
2. At a minimum, the following events are logged:
   - Successful and failed sign-ins, and sign-outs
   - Changes to accounts, roles and permissions
   - Use of privileged and administrator access
   - Access to Restricted information, such as customer personal information
   - Changes to system configuration, security settings and code on protected branches
   - Security alerts, malware detections and firewall decisions
   - Starting and stopping of logging and security tools
   - Payment and transaction processing errors and exceptions
3. Each log entry records who did what, to what, from where, when and with what result.
4. Logs must not contain passwords, full card numbers, secrets or other data that the log does not need. Personal information in logs is limited to what is needed to investigate.

### Protecting logs

5. Logs are sent in near real time to a central logging platform that the people who administer the source systems cannot change or delete.
6. Access to logs and to the logging platform is limited to named security and audit staff, uses multi-factor authentication, and is itself logged.
7. Logs are kept for at least 12 months, with the most recent 3 months searchable at once. Longer periods apply where law or contract requires them.
8. Clocks on all systems are synchronised to an approved time source, so that events from different systems can be put in order.

### Monitoring

9. The central logging platform raises alerts for events that suggest an attack or misuse. The alert rules cover at least:
   - Repeated failed sign-ins, and sign-ins from unusual places or at unusual times
   - Administrator sign-ins, new administrator accounts and changes to privileged roles
   - Cloud administrator and emergency account use
   - Secrets or keys detected in code or logs
   - Large or unusual downloads of customer data
   - Disabling of logging, backup or security tools
   - Unusual payment or transaction patterns
10. Alerts are triaged within 1 hour for High and Critical alerts during business hours, and within 4 hours outside business hours, until 24 hour monitoring is in place.
11. Alert rules are reviewed every quarter and after every incident, to remove noise and fill gaps.
12. Suspected incidents found through monitoring are handled under the incident response policy.

### Capacity and availability

13. The use of storage, processing power and network capacity is monitored for the critical services. Alerts are raised before limits are reached, and capacity is planned ahead of growth.

### Regular review

14. Logs and alerts are reviewed by the security team every week for patterns that single alerts may not show. A summary goes to the CISO every month.
15. The logging and monitoring set-up is tested every year, by creating test events and checking that they are logged and that the alerts fire.

## Roles and responsibilities

| Role | Responsibility |
|---|---|
| CISO | Owns this policy, the alert rules and the monitoring results |
| IT Manager | Runs the logging platform and makes sure systems send logs to it |
| Head of Engineering | Makes sure applications and pipelines produce the required logs |
| Security analysts | Triage alerts, investigate and escalate |
| Service owners | Confirm what their systems must log and respond to alerts about them |
| Data Protection Officer | Advises on personal information in logs |

## Indicators

| Indicator | Target |
|---|---|
| In-scope systems sending logs to the central platform | 100 percent |
| High and Critical alerts triaged within the target time | 95 percent |
| Alert rules reviewed each quarter | 100 percent |
| Annual logging test completed | Yes |

## Exceptions

An exception is requested in writing, assessed for risk, approved by the CISO and given an expiry date of no more than 90 days. The CISO's own exceptions are approved by the CEO.

## Evidence

Logging platform configuration, list of log sources, alert rule lists and review records, triage records, monthly summaries, retention settings and annual test results.

## Related documents

- Information security policy
- Access control policy
- Incident response policy
- Backup and recovery policy
- Risk register and risk treatment plan

## Review

This policy is reviewed at least once a year, and after any incident where logging or monitoring failed to help.
