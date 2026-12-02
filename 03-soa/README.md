# Statement of Applicability

`statement-of-applicability.xlsx` lists all 93 controls from ISO/IEC 27001:2022 Annex A, grouped into
Organizational, People, Physical and Technical controls. A second sheet, Summary, counts controls by theme
using formulas.

## Columns

| Column | Purpose |
|---|---|
| # and Control Objective / Control | Annex A control number and title |
| Control Description | Requirement wording |
| Controls Included | Yes or No (dropdown) |
| Control Applicable | X when the control applies |
| Control Implemented | X once the control is operating |
| Reason for Selection | X under Legal Requirements, Contractual Obligations, Business Requirements and Risk Assessment |
| Reference to Control Document/Evidence | Policy, procedure or evidence path in this repository. Paths marked (planned) are documents still to be written |
| Justification for Non-Selection | Required when Controls Included is No |

## How to complete it

1. Decide whether each control is included, based on the risk assessment and legal requirements.
2. Tick at least one reason for selection for every included control.
3. For an excluded control, set Controls Included to No, clear the X marks and write the justification.
4. Mark Control Implemented only when the control is operating, and add the evidence reference.
5. Update the version and date in the header and commit through a pull request.

The ISMS checks workflow validates the workbook on every pull request. Run it locally with
`pip install openpyxl` and `python .github/scripts/check_soa.py`.

Control titles follow the 2022 edition of the standard. Check them against your licensed copy before publishing.
