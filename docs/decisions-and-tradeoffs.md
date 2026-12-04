---
title: Decisions and trade-offs
version: 0.2
status: Draft
owner: CISO
approved_by:
approval_date:
next_review: 2027-12-01
classification: Public (demonstration only)
---

# Decisions and trade-offs

This document records the judgement calls that shaped the ISMS for Sable Digital Bank (fictional). Each entry gives the context, the options considered, what was given up, and what would make the bank revisit the decision.

## D-001 Risk methodology: qualitative 5x5 matrix

**Decision:** Score risks on a qualitative 5x5 matrix instead of a quantitative model.

**Context:** A young digital bank with limited loss data and a small security team.

**Options considered:** A quantitative model was rejected for now because the data to support it does not exist yet. A 3x3 matrix was rejected because it hides differences between risks.

**Trade-offs and accepted risk:** Less precision in exchange for speed and shared understanding. Ratings are judgement based in year one, and the board accepts that.

**Review trigger:** Twelve months of incident and loss data, or a regulator request for quantification.

## D-002 Response times tied to risk appetite

**Decision:** The risk methodology, risk appetite statement and risk treatment plan all use the same limits: Critical risks treated within 30 days, High within 90 days, Medium within 180 days.

**Context:** Earlier drafts had target dates that did not match the written limits. A check of the register against the methodology found High risks with dates beyond 90 days.

**Options considered:** Relax the limits to fit the dates, or move the dates to fit the limits. The dates were moved, because the limits come from the board's appetite.

**Trade-offs and accepted risk:** Tighter dates put pressure on the engineering team. Any action that cannot meet its date needs a written exception rather than a quiet extension.

**Review trigger:** Repeated missed dates, which would suggest the limits or the resources need review.

## D-003 Branch protection on the main branch

**Decision:** The main branch is protected by a ruleset named Protect main. It blocks deletion and force pushes, requires every change to arrive through a pull request, and requires the Markdown lint and SoA coverage checks to pass before merging.

**Context:** The repository is operated as a controlled ISMS, so changes to approved documents need a recorded route. This supports Annex A controls 8.4 (access to source code), 8.32 (change management) and 5.37 (documented operating procedures).

**Options considered:** Rely on good habits without enforcement, or enforce the route with GitHub rules. Enforcement was chosen. A direct commit to main was tested and blocked, and the evidence is kept in the records folder.

**Trade-offs and accepted risk:** The number of required approvals is set to 0. This repository has a single maintainer, and GitHub does not allow an author to approve their own pull request, so a higher number would block all changes. The compensating controls are the required status checks, the permanent pull request record and the release tags. In a real organisation this would be at least 1, and 2 for production repositories.

**Review trigger:** A second maintainer joining the project, at which point the required approvals and CODEOWNERS review should be switched on.

## D-004 Signed commits and linear history deferred

**Decision:** The rules requiring signed commits and linear history are not yet enabled.

**Context:** Both are listed in the GitHub baseline. Signed commits need a signing key on each contributor's computer, and linear history changes how pull requests are merged.

**Options considered:** Enable now and risk blocking all merges, or enable once signing is set up. The second option was chosen.

**Trade-offs and accepted risk:** Commit authorship cannot yet be cryptographically verified. This is a low risk in a single-maintainer demonstration project and is recorded as an open improvement.

**Review trigger:** Commit signing set up on the maintainer's computer.

## D-005 Regulatory mapping records Joint Standard themes only

**Decision:** The mapping lists Joint Standard themes and leaves clause numbers blank until they are taken from the official text.

**Context:** The official clause numbering could not be confirmed from a reliable source. A guessed number in a compliance document is worse than a blank.

**Options considered:** Fill in numbers from secondary sources, or record themes only. Themes only was chosen.

**Trade-offs and accepted risk:** The mapping is less precise for now. POPIA sections and PCI DSS requirement numbers were checked and are included.

**Review trigger:** Official text obtained from the Prudential Authority or the Financial Sector Conduct Authority.

## D-006 No control marked Implemented yet

**Decision:** Every included control in the Statement of Applicability is marked applicable but not implemented.

**Context:** The documents are drafts without fictional board approval, and operating evidence does not exist yet.

**Options considered:** Mark controls implemented based on a drafted document, or wait for evidence. Waiting was chosen, because the automated check requires an evidence reference before a control can be marked implemented.

**Trade-offs and accepted risk:** The implementation status looks low at this stage. It will rise as evidence is added, and the commit history shows the progress.

**Review trigger:** Approval of the policy set and the first access review, backup test and vulnerability scan records.
