# Formal accessibility audit and reporting

Adapt depth to scope; routine UI changes do not require a full formal report.

## Analysis phase (read-only)

- Inventory UI, platform and component versions, existing accessibility mechanisms, critical workflows, supported AT, documentation and test tools. Identify full, sampled and excluded scope.
- Establish one catalogue of applicable legal/contractual and normative requirements, technical target and optional usability guidance. Use version-specific sources; map shared requirements once and retain multiple references. For desktop use applicable BIT inklusiv test steps plus target-version gap checks.
- If agent delegation is permitted and available, partition by standards, UI/semantics, keyboard/focus, visuals/scaling and testing as appropriate. One lead consolidates results; avoid duplicated research and overlapping edits. Use evidence from the actual application.

## Finding record

| Field | Content |
| --- | --- |
| ID | Stable unique ID |
| Location and category | File/line, screen, widget and relevant state |
| Problem / reproduction | Observable steps and expected vs actual |
| User impact | Affected users and workflows |
| Requirement | Verified standard edition, clause and test step; or advisory |
| Evidence | Code, tree snapshot, manual or automated result, environment |
| Confidence | Confirmed, suspected, or not yet verified |
| Priority | P0 blocker, P1 serious barrier, P2 meaningful improvement, P3 optional optimization |
| Recommendation | Scoped correction, effort, dependencies and risk |

Prioritize by user impact and task criticality, not number of violations. Group recurring problems and list known affected areas. Separate optional usability observations; do not classify missing evidence as a pass or as a confirmed violation.

## Requirements and test matrix

| Requirement ID / edition / clause | Source / test step | Applicability and reason | Component / workflow | Method | Result | Evidence | Finding IDs |
| --- | --- | --- | --- | --- | --- | --- | --- |

Results: fulfilled, partially fulfilled, not fulfilled, not applicable (justify), not tested, not assessable due to unavailable normative basis. Keep official procedure ratings separately when applied. Never use invented standard section numbers or declare full compliance from sampled tests.

## Deliverable

For formal audits include management summary, scope and inventory, current strengths and blockers, prioritized findings, requirement/test matrix, third-party constraints, risks, estimated effort with assumptions, proposed remediation plan and open questions/test limitations. Recommend a pilot before broad shared-component changes where appropriate. Separate high-contrast-specific findings if requested without dropping them from overall applicability.

For audit-only requests stop after report. For authorized implementation map change sets to findings, keep scope small, test and document each; retain a record of changes, evidence, remaining risks and updated matrix. Independent review if required and possible; no claim of independence without another actual reviewer. Do not declare legal conformity or certification without the relevant complete evidence and authorized assessment.
