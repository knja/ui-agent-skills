---
name: frontend-design
description: >-
  Design, implement or refactor application screens, web pages, dashboards, forms, navigation and responsive frontend components. Use for UI implementation and visual design, not backend-only tasks.
---


# Frontend design

Build interfaces that help people finish their tasks. Visual style must fit the product, not a generic template.

## Discover
- Read repository instructions and inspect the existing routes, components, styles, tokens, localization and tests. Preserve unrelated work.
- Identify the audience, primary task, important information and required states. Infer reasonable defaults from the repository; disclose consequential assumptions.
- For a new product, select a coherent visual direction based on its content, audience and brand. For an existing product, extend its established language unless redesign is requested.
- Read [design principles](references/design-principles.md) for new layouts or visual direction and [UI smells](references/ui-smells.md) before introducing decorative elements.

## Design and implement
1. Prioritize the main task and content; choose a layout appropriate to the workflow before selecting visual treatments.
2. Use typography, spacing and alignment to organize information. Use boundaries, cards and icons only where they improve comprehension or interaction.
3. Reuse accessible components and semantic tokens. Extend existing primitives before adding dependencies or inventing a parallel system.
4. Make controls operational. Connect them to existing data and actions; do not fabricate live status, metrics or working integrations. Clearly distinguish authorized prototypes from production behavior.
5. Cover relevant loading, empty, error, success, disabled and permission states. Preserve inputs on recoverable errors; prevent accidental duplicate submissions.
6. Use concise, task-oriented copy and the product's locale. Support keyboard navigation, focus, contrast and reduced motion. For accessibility design and verification use the `accessibility` skill when available (including applicable EN 301 549 requirements and platform-specific checks); for copy use ux-writing guidance when available.
7. Design for narrow and wide layouts, realistic data, long strings and localization. Keep primary content usable without arbitrary truncation.
8. Avoid unrelated rewrites. Do not silently change business logic, API contracts, permissions or persistence to make a UI easier to build.

## Verify
- Run relevant repository checks and inspect the actual rendered UI if browser tooling is available. Exercise real controls and relevant state transitions.
- Review representative narrow and wide viewports, keyboard flow, focus, overflow, contrast, content hierarchy and unnecessary decoration.
- Use [review checklist](references/review-checklist.md). For a deeper independent review, use ui-review if available.
- Report what changed, checks actually run and any unverified behavior. Never claim a visual or accessibility check passed without evidence.
