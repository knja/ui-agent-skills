# Web implementation and tests

Use applicable EN web requirements plus [WCAG 2.2](https://www.w3.org/TR/WCAG22/). The following are selected checks, not a complete audit. [ARIA APG](https://www.w3.org/WAI/ARIA/apg/) offers informative patterns; prefer native HTML and avoid redundant ARIA.

- Semantic HTML, real buttons/links, headings, landmarks, labels, meaningful accessible names; use ARIA roles/states only when needed and implement matching behavior. Test DOM and accessibility-tree order, skip/bypass mechanisms, language, dialogs, menus, grids and dynamic updates.
- Keyboard access/traps (2.1.1/2.1.2), focus order (2.4.3), visible focus (2.4.7) and focus not entirely obscured by author-created content (2.4.11). Aim for fully visible focus as engineering practice.
- Contrast (1.4.3): 4.5:1 normal text, 3:1 large text; relevant non-text controls/graphics (1.4.11): 3:1, subject to criterion exceptions. Test real composited colors and states. No color-only meaning (1.4.1).
- Text resize to 200% (1.4.4), reflow at equivalent 320 CSS px width or 256 CSS px height as applicable (1.4.10), text-spacing overrides (1.4.12), permitted exceptions. Test zoom and narrow/wide viewports separately.
- Target size (2.5.8): 24×24 CSS px minimum or applicable exceptions (including spacing). Dragging alternatives (2.5.7), pointer cancellation and label-in-name as applicable. Do not treat 44×44 as a universal AA requirement.
- Labels/errors (3.3.1–3.3.3), accessible name/role/value (4.1.2), status messages (4.1.3); verify redundant entry and accessible authentication (3.3.7/3.3.8) when applicable. Check consistent help (3.2.6).
- Respect prefers-reduced-motion and forced-colors as practical; assess moving content and flashing against applicable criteria (2.2.2, 2.3.1). Test system high-contrast settings, keyboard-only use, screen reader and zoom.
- Use existing browser testing tools, axe or equivalent, and inspect live UI/accessibility tree. Run manual keyboard and representative screen reader/browser combinations. For embedded webviews test both DOM and native host boundary, including focus transitions.
