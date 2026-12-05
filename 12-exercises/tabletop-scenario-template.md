---
title: Tabletop exercise report
version: 0.1
status: Draft
owner: CISO
approved_by:
approval_date:
next_review: 2027-12-01
classification: Public (demonstration only)
---

# Tabletop exercise report: leaked GitHub token

## Summary

This report records a tabletop exercise for Sable Digital Bank (fictional). The scenario tested how well the bank's documented incident response, access control and data protection arrangements would cope with a leaked developer token that leads to exposure of customer data. The exercise supports Annex A controls 5.24 to 5.28 and 8.15, and tests the treatment of risks R-001, R-010, R-011 and R-013.

The exercise was a desk-based simulation. The participants' answers were written from the documents as they stand today, so the findings show gaps in the documents and not failures by real people.

## Details

| Item | Entry |
|---|---|
| Date | 2026-12-05 |
| Type | Tabletop, discussion based |
| Facilitator | CISO (fictional role) |
| Participants | CISO, Head of Engineering, IT Manager, Data Protection Officer, Legal adviser, Communications lead (all fictional roles) |
| Documents used | Incident response policy, access control policy, logging and monitoring policy, data protection and classification policy, supplier security policy, risk register |

## Objectives

- Test detection, escalation and decision making
- Test the decisions on regulator and customer notification
- Test whether the documents give clear instructions to the people who need them
- Find gaps in procedures, tools and contacts

## Scenario

A developer's personal access token for the GitHub environment is accidentally posted in a public code snippet on a forum. Within hours, an attacker uses the token to copy several private repositories. One of them contains a cloud access key. The attacker uses the key to read a storage area that holds a customer data extract.

## Injects and discussion

| Time | Inject | Expected actions | What the exercise found |
|---|---|---|---|
| T+0 | Secret scanning sends an alert that a token was found in a public place | Confirm the alert is real, revoke the token, start an incident record | Secret scanning would raise the alert. The policy says to triage within 4 hours outside business hours, which was too slow for a leaked token. Revocation was clear from the access control policy |
| T+1 hour | The GitHub audit log shows the token was used to clone private repositories from an unknown address | Preserve logs, find which repositories were copied, classify the incident | Classification was clear from the severity table. The team could not say quickly which secrets sit in which repositories |
| T+3 hours | A cloud access key from one of the copied repositories is used from an unknown address | Disable the key, check what it could reach, treat as a High or Critical incident | The team agreed to disable the key. They could not say which other keys were stored in code, and so could not tell what else was exposed |
| T+5 hours | Cloud logs show a customer data extract was read | Treat as a security compromise, inform the Data Protection Officer, decide on notification | The Data Protection Officer was clear on POPIA section 22. There was no written procedure with decision points, and nobody could state the reporting deadline for the financial sector regulator |
| T+8 hours | A journalist asks about a rumour of a data leak | Hold a single approved statement, route all contact through the CEO | The policy names the CEO as the spokesperson. No draft holding statements exist |

## What worked well

- The severity table gave a quick and shared view of the incident level
- The incident response policy made it clear who could contain without approval
- Secret scanning and push protection are switched on, so the leak would have been detected
- The Data Protection Officer and the CISO knew their roles from the roles document
- The access control policy was clear on revoking tokens and using short-lived credentials

## Findings and actions

Each action is to be raised as a GitHub Issue using the risk treatment template, with an owner and a due date.

| Finding | Rating | What the exercise showed | Recommendation | Owner | Due | Linked risk |
|---|---|---|---|---|---|---|
| F-01 | High | There is no written breach notification procedure. Decision points and decision makers were unclear | Write a breach notification procedure with decision points, named decision makers and draft notices | Data Protection Officer | 2027-03-02 | R-011 |
| F-02 | High | The deadline for reporting a significant cyber incident to the financial sector regulator was not known | Take the timeline from the official text of the Joint Standard, then record it in the regulatory mapping and the incident response policy | CISO | 2027-03-02 | R-011 |
| F-03 | High | There is no list of the keys and secrets stored in code or in cloud accounts, so the team could not say what was exposed | Build a secrets inventory, move secrets into a managed vault, and rotate keys on a schedule | Head of Engineering | 2027-03-02 | R-010 |
| F-04 | Medium | Alerts outside business hours are triaged within 4 hours, which is too slow for a leaked credential | Treat a leaked-credential alert as an urgent page, and set up an on-call rota until 24-hour monitoring exists | CISO | 2027-05-31 | R-001, R-013 |
| F-05 | Medium | The contact list for the cloud provider's emergency support and the regulators had gaps and has not been tested | Complete the contact list, add emergency contacts, and test it every year | IT Manager | 2027-05-31 | R-013 |
| F-06 | Low | Evidence preservation depended on one person's knowledge, with no checklist | Write a short checklist for preserving logs, images and messages | IT Manager | 2027-05-31 | R-001 |
| F-07 | Low | No draft holding statements exist for customers or the media | Write approved holding statements for the CEO to adapt | Communications lead | 2027-05-31 | R-011 |

## Lessons learned

- The documents describe the right principles, but the detail needed in the first hours of a real incident is missing in a few places
- Knowing where secrets are stored is as important as being able to revoke them
-
