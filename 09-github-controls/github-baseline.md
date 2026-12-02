---
title: GitHub organisation security baseline
version: 0.1
status: Draft
owner: Head of Engineering
approved_by:
approval_date:
next_review: 2027-12-01
classification: Public (demonstration only)
---


# GitHub organisation security baseline

Each row is a control with an owner, a way to prove it and a review frequency. Export screenshots or API output
to `06-records/` as evidence.

## Organisation settings

| Setting | Required configuration | Annex A | Evidence | Review |
|---|---|---|---|---|
| Authentication | SSO with enforced MFA for all members | 5.17, 8.5 | Org security settings export | Quarterly |
| Base permissions | Read or none; write through teams | 5.15, 5.18, 8.3 | Org member privileges screen | Quarterly |
| Owners | Maximum of 3, named, with MFA | 8.2 | Owner list | Quarterly |
| Repository creation | Private by default, creation restricted | 5.12, 8.4 | Org repository policy | Annually |
| Third-party apps | OAuth app access restricted, approvals required | 5.19, 5.21 | App approval list | Quarterly |
| Actions policy | Allow only approved actions, pin to SHA | 5.21, 8.25 | Actions settings | Quarterly |
| Workflow token | Default read-only GITHUB_TOKEN | 8.2, 8.9 | Actions settings | Annually |
| Audit log | Stream to a SIEM or storage, retain at least 12 months | 8.15, 8.16 | Streaming configuration | Annually |
| Personal access tokens | Fine-grained only, approval and expiry required | 5.17, 8.5 | PAT policy | Quarterly |
| Offboarding | Access removed on leaving, within 24 hours | 5.18, 6.5 | Offboarding records | Per event |

## Repository ruleset for protected branches

Apply to `main` and any release branches.

- Require a pull request before merging
- Require at least 1 approval (2 for production repositories)
- Require review from code owners
- Dismiss stale approvals on new commits
- Require status checks to pass (`ISMS checks`)
- Require signed commits
- Require linear history
- Block force pushes and deletions

## Repository security features

- Dependabot alerts and security updates
- Secret scanning with push protection
- Code scanning (CodeQL) on code repositories
- Private vulnerability reporting enabled
- A `SECURITY.md` describing how to report vulnerabilities

## Working alone

A solo maintainer cannot approve their own pull request. For a portfolio, either add a second account you control
as reviewer, or allow admin bypass and document it as a known limitation and compensating control in
`docs/decisions-and-tradeoffs.md`. Be honest about this in the README. It shows maturity.

## Evidence automation (optional extension)

Write a small script using the GitHub REST API or the `gh` CLI that exports rulesets, member lists and security
settings to `06-records/` on a schedule. Cite it as continuous control monitoring in your roadmap.
