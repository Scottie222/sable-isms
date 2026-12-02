---
title: Tabletop exercise
version: 0.1
status: Draft
owner: CISO
approved_by:
approval_date:
next_review: 2027-12-01
classification: Public (demonstration only)
---


# Tabletop exercise: scenario and after-action report

## Scenario

Example: a developer's GitHub token is leaked in a public repository. Within hours, an attacker uses it to
read private repositories and a cloud key stored in code.

## Objectives

- Test detection, escalation and decision making
- Test regulatory and customer notification decisions
- Identify gaps in runbooks and tooling

## Participants

CISO, Head of Engineering, IT Manager, DPO, Legal, Communications (fictional personas).

## Injects

| Time | Inject | Expected actions |
|---|---|---|
| T+0 | Secret scanning alert received | Triage, confirm validity |
| T+1h | Evidence of unauthorised cloning | Revoke token, preserve logs |
| T+3h | Cloud key used from unknown IP | Invoke incident response, contain |
| T+6h | Possible customer data accessed | Decide on regulator and customer notification |

## After-action report

| Finding | Rating | Recommendation | Owner | Issue |
|---|---|---|---|---|
| | | | | |

## Lessons learned

What worked, what did not and what changes to policy, procedure or tooling follow.
