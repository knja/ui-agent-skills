---
name: ui-review
description: >-
  Audit an existing interface, screenshot or frontend diff for usability, visual hierarchy, generic AI UI smells, interaction problems and regressions. Use for UI critique or cleanup; do not modify files unless asked to fix or refactor.
---


# UI review

## Establish scope
- Read repository instructions and identify the screens, diff or screenshots in scope. Determine the intended user workflow and product conventions.
- Review requests are read-only by default. If explicitly asked to fix, make targeted changes and verify them.
- Inspect rendered screens and exercise representative interactions when tooling permits. If only source or screenshots are available, separate observable evidence from hypotheses.

## Inspect
Use [audit rubric](references/audit-rubric.md) to assess task clarity, information hierarchy, unnecessary decoration, copy, consistency, responsiveness, interaction states and accessibility. Do not penalize intentional branding or personal taste. Do not infer functional behavior from appearance alone.

For accessibility-specific findings or formal accessibility audits, use the `accessibility` skill when available. Determine applicable requirements and platform; distinguish accessibility violations from usability preferences and never infer conformity from a visual review.

## Report
- Prioritize findings by impact: critical (core task blocked or serious harm), high (major usability or accessibility barrier), medium (meaningful friction), low (minor polish).
- For each finding give location (file/line or screen/element), observed evidence, user impact, and a concrete minimal correction. Flag uncertain findings and verification steps.
- Avoid duplicate findings and unsupported numeric design scores. Mention what already works only when it informs what should be preserved.
- If fixing, preserve unrelated behavior and design identity, address root causes, and rerun relevant checks. Report remaining risks.
- State what was reviewed and what could not be checked. If no material issues were found, say so without inventing findings.
