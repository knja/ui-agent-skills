# Audit rubric

| Area | Inspect | Evidence to collect |
| --- | --- | --- |
| Task flow | Main action, discoverability, navigation, completion and recovery | Actual steps, failed actions |
| Hierarchy | Content priority, alignment, density, redundant sections | Screen location and example |
| Decoration | Pointless headings, repeated containers, simulated activity, generic effects, redundant iconography | Element and purpose or lack of purpose |
| Copy | Unclear actions, internal jargon, repeated text, misleading claims | Exact UI string |
| Consistency | Token and component drift, inconsistent interaction patterns | Files and comparable elements |
| Responsive | Overflow, inaccessible actions, broken order, long content | Viewport and reproduction |
| Accessibility | Keyboard, names, focus, contrast, errors, semantics | Test or source evidence; distinguish unverified issues |
| State | Loading, empty, errors, success, disabled, permissions | Actual reproduction or code path |

Example: High — Settings, Save button: keyboard focus disappears after validation failure; keyboard users cannot reliably recover. Preserve focus on the invalid field and announce the error; retest with Tab and Enter.
