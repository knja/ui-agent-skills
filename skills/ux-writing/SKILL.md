---
name: ux-writing
description: >-
  Write, review or refactor user-facing interface text, labels, buttons, forms, onboarding, empty states, validation, notifications and errors. Use for product microcopy and localization-aware UI strings.
---


# UX writing

- Inspect existing terminology, locale files, tone, domain rules and the actual action or state the string describes. Preserve established vocabulary unless it causes confusion.
- Write for the person using the product, not the implementation. Use specific verbs and objects; avoid vague promises, redundant instructions and internal architecture unless it affects the user's decision.
- Headings describe the content. Button labels identify the action and, when needed, the object. Destructive confirmations identify what is affected and whether recovery is possible.
- For errors, explain what happened and a valid recovery step when known. Do not expose raw stack traces, secrets, or irrelevant technical details. Never invent causes or promise outcomes the system cannot deliver.
- Loading, empty, permission and success copy must match real state. Do not imply work is complete or data is safe without evidence.
- Use sentence case unless product conventions differ. Keep labels concise without making them ambiguous. Respect inclusive language and the target locale.
- Reuse the repository localization system; preserve keys, interpolation, pluralization and escaping. Avoid concatenating translatable fragments. Do not silently translate an entire product.
- Read [copy patterns](references/copy-patterns.md) for examples. Verify changed copy in context and run relevant localization or UI tests if available.
- For copy-only work, do not change unrelated functionality or styling. Report assumptions about behavior and unverified strings.
