# Evidence-based verification

Scale verification to the requested scope. Use [web](web.md), [native software](native-software.md) or [WPF](wpf.md) for platform checks. Formal assessments also require [audit and reporting](audit-reporting.md).

1. Inventory relevant UI and states; establish representative and critical end-to-end workflows. Record environment (build/commit, OS, browser/device, screen reader/tool versions, settings, test data).
2. Static analysis: inspect code, native primitives, styles/tokens, focus/state handlers and semantics. Record file/line evidence; do not infer runtime pass from source alone.
3. Inspect rendered UI and accessibility tree. Compare visual labels/state with programmatic properties. Exercise dynamic changes, dialogs, errors, complex widgets and notifications.
4. Run existing automated accessibility and regression tests; record command/tool, scope, result and limitations. Automation finds only some barriers and is not a conformity assessment.
5. Manually exercise keyboard or equivalent input, focus order and restoration, screen reader navigation/announcements/actions, zoom/scaling, contrast themes, alternative inputs and motion preferences. Use meaningful realistic data; do not modify production data.
6. Where appropriate perform user testing with disabled people; distinguish actual user research from internal review. Verify help and generated documents/media when in scope.
7. Retest after fixes, including business logic and performance for sensitive changes. Link evidence to findings/requirements. Request independent review when required by project and available; do not call self-review independent.

If GUI, OS, devices, screen reader, tools or full standard text are unavailable: continue static checks, state exactly what was unavailable, provide reproducible manual test steps with expected outcome, and mark unexecuted tests as not tested. No fabricated test passes, compliance declarations or assumed vendor support.
