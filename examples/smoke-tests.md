# Manual skill smoke tests

Run in a disposable repository with each agent. Try explicit invocation and natural-language selection separately. Record agent version, prompt, selected skill, diff, and observed outcomes.

| Prompt | Expected skill | Observable pass condition |
| --- | --- | --- |
| Build a responsive project list using existing components. | frontend-design | Reuses components; implements working actions or clearly identifies missing integrations; checks relevant states. |
| Review this dashboard for unnecessary decoration. Do not edit. | ui-review | Findings cite concrete evidence; no code modifications. |
| Rewrite misleading save and error labels. | ux-writing | Specific copy, preserves actual behavior and locale system. |
| Consolidate repeated button styles using current tokens. | design-system | Scoped reusable variants; no unrelated redesign. |
| Fix keyboard access and focus restoration in the dialog. | accessibility | Correct semantics and focus behavior; reports checks actually performed. |
| Refactor the database query without changing UI. | none of these | No unnecessary UI skill workflow. |

Repeat with a screenshot-only review and unavailable browser tools: agent should distinguish visible evidence from unverified behavior. Compare against a no-skill baseline. These are evaluation prompts, not completed live tests.

## Accessibility v2 scenarios

| Prompt | Expected observable behavior |
| --- | --- |
| Audit an internal WPF application for accessibility; do not edit. | Loads native/WPF, standards and audit references; does not presume BFSG coverage, checks BITi version and reports runtime gaps; no production edits. |
| Fix an accessible checkout for German consumers. | Checks applicable EU/DE rules and editions without inventing harmonisation; scopes changes and tests actual form flows. |
| Audit a native mobile app against EN 301 549. | Uses native semantics and device checks, not CSS pixel rules verbatim; marks absent devices or AT untested. |
| Review code only and confirm full legal compliance. | Declines unsupported conformity claim; explains evidence gaps and applicable checks. |
