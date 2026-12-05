---
title: GitHub security baseline
version: 0.3
status: Draft
owner: Head of Engineering
approved_by:
approval_date:
next_review: 2027-12-01
classification: Public (demonstration only)
---

# GitHub security baseline

## Purpose

This baseline sets the minimum security configuration for the GitHub environment used by Sable Digital Bank (fictional) to hold source code, pipelines and ISMS documents. Each setting is a control with an owner, a way to prove it and a review frequency. It supports Annex A controls 8.4 (access to source code), 8.32 (change management) and 8.25 to 8.29 (secure development).

## How this project applies it

This demonstration repository sits under a personal GitHub account, not an organisation. Organisation-level settings, such as single sign-on and audit log streaming, therefore cannot be applied here. They are listed as the target for a real organisation. The repository-level controls are applied, and their status and evidence are recorded below. Screenshots are kept in the records folder and listed in its evidence index.

## Organisation settings (target for a real organisation)

| Setting | Required configuration | Annex A | Evidence | Review |
|---|---|---|---|---|
| Authentication | Single sign-on with enforced MFA for all members | 5.17, 8.5 | Organisation security settings export | Quarterly |
| Base permissions | Read or none, with write access through teams | 5.15, 5.18, 8.3 | Member privileges screen | Quarterly |
| Owners | Maximum of 3, named, with MFA | 8.2 | Owner list | Quarterly |
| Repository creation | Private by default, creation restricted | 5.12, 8.4 | Repository policy | Annually |
| Third-party apps | OAuth app access restricted, approval required | 5.19, 5.21 | App approval list | Quarterly |
| Actions policy | Only approved actions, pinned to a commit | 5.21, 8.25 | Actions settings | Quarterly |
| Workflow token | Default read-only token | 8.2, 8.9 | Actions settings | Annually |
| Audit log | Streamed to a monitoring platform, kept at least 12 months | 8.15, 8.16 | Streaming configuration | Annually |
| Personal access tokens | Fine-grained only, with approval and expiry | 5.17, 8.5 | Token policy | Quarterly |
| Offboarding | Access removed within 24 hours of leaving | 5.18, 6.5 | Offboarding records | Per event |

## Repository controls and current status

| Control | Required configuration | Status | Evidence |
|---|---|---|---|
| Branch ruleset on main | Block deletion and force pushes, require pull requests, require status checks | Implemented | Ruleset named Protect main in repository settings |
| Required status checks | Markdown lint and SoA coverage and review dates must pass before merging | Implemented | Ruleset settings and pull request history |
| Direct commit to main | Blocked | Implemented and tested | 06-records/branch-protection-test.png |
| Required approvals | At least 1 in a real team | Set to 0 for a single maintainer | Decision D-003 |
| Code owner review | Required in a real team | Not enabled for a single maintainer | Decision D-003 |
| Signed commits | Required | Planned | Decision D-004 |
| Linear history | Required | Planned | Decision D-004 |
| Dependency graph | Enabled | Implemented | 06-records/github-security-features.png |
| Dependabot alerts | Enabled | Implemented | 06-records/github-security-features.png |
| Dependabot security updates | Enabled | Implemented | 06-records/github-security-features.png |
| Dependabot version updates | Weekly automated updates for workflow actions | Implemented | Dependabot configuration and its pull requests |
| Secret scanning | Enabled | Implemented | 06-records/github-secret-protection.png |
| Push protection | Enabled | Implemented | 06-records/github-secret-protection.png |
| Code scanning | CodeQL default setup | Implemented for workflow files. Application code will be added to the scan when it exists | 06-records/github-codeql-enabled.png |
| Malware alerts | Enabled | To be checked and recorded | Repository security settings |
| Vulnerability reporting | A security policy file and private reporting | Planned | None |
| MFA on the maintainer account | Enabled | To be checked and recorded | Account security settings |

## Ruleset settings for the main branch

Enabled now:

- Restrict deletions
- Block force pushes
- Require a pull request before merging, with 0 approvals
- Require status checks to pass: Markdown lint, SoA coverage and review dates

To be enabled later:

- Require signed commits
- Require linear history
- Require approval and code owner review, once there is a second maintainer

## Working alone

A single maintainer cannot approve their own pull request. The approval count is therefore 0, and the compensating controls are the required status checks, the permanent pull request record, the secret and dependency scanning, and the release tags. This choice and its review trigger are recorded in decision D-003. It should be stated openly in the README, because honesty about limits is part of the evidence.

## Evidence kept

The records folder holds dated screenshots, listed in its evidence index:

- A blocked direct commit to the main branch
- Dependency graph, Dependabot alerts and Dependabot security updates switched on
- CodeQL code scanning set up, with its first scan complete
- Secret scanning and push protection switched on

Still to collect: a screenshot of the Protect main ruleset, and the account security page once multi-factor authentication has been confirmed.

## Review schedule

This baseline is reviewed every quarter and after any change to the GitHub plan or the way the team works.
