---
name: accessibility
description: >-
  Design, audit, implement and verify accessible software across web, desktop, mobile and hybrid applications. Use for accessibility, a11y, Barrierefreiheit, EN 301 549, BITV, BFSG, EAA, WCAG, keyboard navigation, focus, assistive technology, screen readers, contrast, scaling, accessible forms and compliance-related engineering.
---

# Accessibility

Make real user workflows perceivable, operable, understandable and robust for people with sensory, motor, cognitive, age-related, temporary or situational impairments. Accessibility is a design and acceptance criterion, not cosmetic polish.

## 1. Determine scope and authority

- Read repository instructions. Identify platform, UI technology, component versions, supported operating systems/browsers, user groups, critical tasks, deployment markets, customer type and contractual requirements.
- For European/German projects, use current EN 301 549 as the primary technical target (V4.1.1 at package release), and applicable WCAG 2.2 A/AA criteria. Apply the relevant EN requirements beyond WCAG. For other jurisdictions retain these as engineering defaults unless the project specifies a different target; verify local requirements when relevant.
- For legal, procurement or formal audit work, read [standards and legal applicability](references/standards-eu-de.md). Establish the applicable edition, legal scope, exceptions, contracts and publication status separately from the engineering target. Recheck official sources at the time of assessment. Do not equate publication with legal harmonisation or assume every project is subject to BFSG or BITV.
- Use WCAG2ICT for non-web interpretation, not a direct transplantation of HTML or CSS rules. Use the actual platform accessibility APIs.
- In a formal audit, create a deduplicated requirements catalogue and scope inventory before judging conformity. If sources or context are missing, document uncertainty; ask targeted questions only when needed. Continue safe engineering work where possible.

## 2. Work according to the requested mode

- Audit/review/analysis: read-only for production code; report findings, evidence and prioritized recommendations. Do not start implementation without explicit authorization.
- Design/implementation/fix: the request authorizes changes within its scope; do not require a separate approval for every routine change. Preserve business rules, interfaces, state, architecture, unrelated work and supported platforms. For high-risk changes, migrations, new dependencies, vendor upgrades or tool installations obtain approval when not already authorized.
- Use existing accessible primitives and platform-supported APIs first. Inspect their actual runtime behavior before adding custom semantics. Verify third-party capabilities against installed versions. Do not disable virtualization or other accessibility/performance features indiscriminately.
- Delegate independent investigations or review only if agents are available and permitted. Use one shared requirement catalogue, avoid overlapping edits, and identify actual reviewer and evidence. A self-review is not independent.

## 3. Apply universal requirements

Read [engineering checklist](references/universal-requirements.md) for detailed criteria. At minimum:

- Ensure complete keyboard or equivalent non-pointer access to applicable workflows. Provide logical navigation, visible and unobscured focus, predictable focus transitions and restoration; avoid traps and pointer-only gestures.
- Expose meaningful accessible names, roles, values, states, relationships and changes through native semantics. Use appropriate announcements without redundant speech; technical identifiers do not replace user-facing names.
- Provide clear labels, instructions, errors and recovery. Preserve valid input; support accessible authentication and critical-action safeguards where applicable.
- Measure actual text and non-text contrast; never rely on color, sound, icons or hover alone for essential information. Make informative media accessible and hide decorative content from assistive technology when appropriate.
- Support text enlargement, zoom, layout changes, contrast preferences, reduced motion and alternative inputs as the platform permits. Do not override accessibility settings without justification.
- Support accessible complex widgets, tables, dialogs, tooltips, notifications and dynamic content. Include help, documents, generated content and multimedia where in scope.

## 4. Select platform guidance

Load only the relevant references:

- Web and webviews: [web](references/web.md).
- Native desktop and mobile, including hybrid shells: [native software](references/native-software.md).
- WPF/Windows UI Automation: [WPF](references/wpf.md), only for WPF projects.
- All platforms: [verification](references/verification.md); for formal assessments also [audit and reporting](references/audit-reporting.md).

## 5. Verify and deliver

- Test representative workflows and relevant states, not just isolated controls. Combine static analysis, rendered inspection, accessibility-tree inspection, automation, manual keyboard/input and screen-reader testing, scaling and preference checks. Use safe test data and existing tools. Add regression tests appropriate to the change.
- Record scope, exact environment, method, result, reproducible evidence, requirement edition and remaining gaps. Distinguish confirmed failures, suspected issues, untested and not applicable (with reason).
- Prioritize by user impact and critical task blockage, not aesthetics or number of scanner alerts. Separate normative findings from optional usability improvements.
- No fabricated tests, clause IDs, vendor support or certification. Automated scans and code review do not establish full conformity. Where a legal conclusion is required, identify what needs qualified review.
