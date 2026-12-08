# Component and token guidance

A token hierarchy may contain primitives (palette, spacing units), semantic roles (surface, text, danger, focus), and component roles where genuinely needed. Avoid a new layer if the existing project already solves the problem.

## Component contract
Specify purpose, public props, supported states, accessibility semantics, layout constraints and composition examples. Use native buttons and links for their intended behavior. Distinguish variants (e.g. destructive) from transient state (e.g. busy).

## Migration
1. Locate duplicated values or components and determine whether they actually share meaning.
2. Map meaningful roles to existing tokens or add a clearly named role.
3. Update scoped consumers, preserving layout and behavior unless change is intended.
4. Verify themes, focus/hover states, contrast and responsive examples. Document exceptions instead of forcing misleading equivalence.

Do not create a token solely to eliminate a legitimate one-off value. Do not conflate colors that happen to match but have different semantic meanings.
