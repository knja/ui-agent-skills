---
name: design-system
description: >-
  Create or extend design tokens, component primitives, variants, themes and shared frontend styling. Use for component libraries, visual consistency, token migration and systematic UI refactoring, not isolated copy edits.
---


# Design system

## Inventory first
- Inspect existing components, styling approach, token definitions, theme modes, documentation, tests, and all affected consumers. Identify the source of truth.
- Respect the current stack and component APIs. Do not install a new UI framework or replace the design system without a justified request.

## Design
- Separate raw values from semantic roles when useful. Prefer semantic colors and shared spacing, type, border and motion scales. Reuse existing names and conventions.
- Create variants for genuine use cases and states, not every incidental visual variation. Keep component contracts small, composable and accessible.
- Model focus, disabled, hover, pressed, selected, loading and invalid states where applicable. Preserve semantics and native interactions.
- Maintain themes, localization, responsive behavior and contrast in supported modes. Do not introduce global CSS side effects.
- Read [component and token guidance](references/component-tokens.md) for migration and API decisions.

## Implement and validate
- Prefer incremental changes and migrate only in-scope consumers; document intentional exceptions. Avoid breaking public props unless authorized, and identify affected consumers if a migration is needed.
- Add or update examples, stories and tests when the repo supports them. Verify representative component states and themes with available tooling.
- Report token/component changes, migration impact, test results and checks not performed. Do not claim full system consistency from a limited review.
