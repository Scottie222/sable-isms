---
title: Risk assessment and treatment methodology
version: 0.1
status: Draft
owner: CISO
approved_by:
approval_date:
next_review: 2027-12-01
classification: Public (demonstration only)
---


# Risk assessment and treatment methodology

## Approach

Asset and scenario based. Risks are identified against assets in `asset-register.csv`, scored on a 5x5 matrix and
recorded in `risk-register.csv`.

## Likelihood

| Score | Description |
|---|---|
| 1 | Rare: not expected in the next 3 years |
| 2 | Unlikely: could happen once in 3 years |
| 3 | Possible: could happen once a year |
| 4 | Likely: could happen several times a year |
| 5 | Almost certain: expected monthly or more often |

## Impact

| Score | Description |
|---|---|
| 1 | Negligible: no customer impact, under R50k |
| 2 | Minor: limited disruption, under R500k |
| 3 | Moderate: customer impact, regulatory query, under R5m |
| 4 | Major: significant breach or outage, regulator action, under R50m |
| 5 | Severe: loss of licence risk, systemic harm, over R50m |

## Rating

Score is likelihood multiplied by impact.

| Score | Rating | Required response |
|---|---|---|
| 1 to 4 | Low | Accept and monitor |
| 5 to 9 | Medium | Treat within 180 days or accept with owner sign-off |
| 10 to 16 | High | Treat within 90 days, executive approval to accept |
| 20 to 25 | Critical | Treat within 30 days, board approval to accept |

## Treatment options

Mitigate, transfer, avoid or accept. Each treatment links to Annex A controls and to a GitHub Issue.

## Review

The register is reviewed quarterly and after any significant incident or change.
