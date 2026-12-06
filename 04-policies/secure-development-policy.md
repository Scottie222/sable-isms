---
title: Secure development policy
version: 0.1
status: Approved
owner: Head of Engineering
approved_by: Chief Executive Officer (fictional)
approval_date: 2026-12-05
next_review: 2027-12-01
classification: Public (demonstration only)
---


# Secure development policy

## Purpose

Ensure software built and operated by Sable Digital Bank is designed, built, tested and released securely.
Supports Annex A controls 8.4, 8.25, 8.26, 8.27, 8.28, 8.29, 8.31 and 8.32.

## Scope

All source code, infrastructure as code and pipelines hosted in the company GitHub organisation, including
code written by contractors.

## Policy statements

1. All code must be stored in company-owned repositories. Repositories are private by default.
2. Access to source code follows least privilege. Write access is granted through teams and reviewed quarterly.
3. Changes to protected branches must be made through pull requests with at least one approving review from
   someone other than the author. Production repositories require code owner review.
4. Commits to protected branches must be signed.
5. Secret scanning with push protection must be enabled on every repository. Secrets must not be stored in code.
6. Dependency scanning and static analysis must run on every pull request. Critical findings block merge.
7. Critical vulnerabilities in dependencies must be remediated within 14 days, High within 30 days.
8. Security requirements and threat modelling are required for new services and for material changes.
9. Development, test and production environments must be separated. Production data must not be used in test
   without masking and CISO approval.
10. Pipelines authenticate to cloud providers using short-lived credentials (OIDC), not long-lived keys.
11. Third-party Actions must be pinned to a commit SHA and approved by the Head of Engineering.
12. Emergency changes follow the emergency change procedure and are reviewed after deployment.

## Roles and responsibilities

| Role | Responsibility |
|---|---|
| Head of Engineering | Owns the policy and the GitHub baseline |
| Developers | Follow secure coding standards and review each other's code |
| CISO | Approves exceptions, reviews metrics |

## Exceptions

Exceptions need a written risk assessment, CISO approval and an expiry date of no more than 90 days.

## Evidence

Branch rules export, code scanning results, vulnerability remediation metrics, access review records.
