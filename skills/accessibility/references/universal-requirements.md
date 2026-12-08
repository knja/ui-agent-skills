# Platform-independent engineering checklist

Use this as engineering guidance; exact normative scope and exceptions come from the applicable requirements catalogue. Evaluate real tasks with users' diverse physical, sensory and cognitive abilities in mind.

## Input and focus
- All essential functions reachable and operable without a mouse where applicable; native keyboard conventions, shortcuts, equivalent alternatives to drag, multipoint gestures and motion activation. Support alternative input/voice control where relevant; visible labels should be reflected in accessible names.
- Logical focus order and visible focus not obscured by overlays, scrolling or sticky content. Restore focus after dialogs, popovers and deletion; choose predictable next focus when the original control disappears. Avoid surprise focus changes and keyboard traps. Modal focus containment must have an accessible exit according to the platform.
- Complex lists, grids, trees, menus, editors, selection and virtualized items retain navigability and state; inspect edit mode, sorting/filtering, headers, scrolling, selection and context menus.

## Semantics and communication
- Expose appropriate names, roles, states, values, labels, descriptions, relationships, hierarchy and reading order through platform semantics; use native widgets before custom ones. IDs are not names. Avoid duplicate announcements and misleading roles.
- Inform assistive technology of relevant status/error/content changes using platform mechanisms; avoid excessive announcements and unexpected focus shifts. Keep visual and programmatic state consistent. Localize accessible text.
- Provide text equivalents for meaningful graphics and alternatives to audio/video, captions and audio description as applicable. Decorative content should not clutter accessibility output.

## Forms, errors and understandable operation
- Clear persistent labels, required indicators, format instructions and accessible descriptions; placeholder or tooltip alone is insufficient for critical instructions. Identify errors in text and programmatically, offer recovery, preserve valid values and avoid duplicate entry where applicable.
- Support accessible authentication and appropriate confirmation, reversal or review of high-impact actions. Do not change business validation or permissions without authorization.
- Consistent navigation and vocabulary, clear feedback, predictable operation, avoid needless complexity. Provide controls for time limits, moving content and automatic updates when required. Clearly distinguish optional cognitive/usability improvements from normative failures.

## Visual access and preferences
- Measure foreground/background contrast for text and functional non-text content in relevant states and themes; provide redundant non-color cues for status, selection, errors and required fields. Do not rely solely on spatial directions, sound, hover or icons for essential instructions.
- Support scaling, text enlargement, magnification, different window sizes/orientation and long translated strings without clipping, overlap or loss of controls. Apply platform-appropriate measures and exceptions; do not import CSS pixel rules into native frameworks uncritically.
- Provide usable targets and alternatives to precision gestures. Respect operating-system preferences for contrast, text, motion and input wherever supported; do not disrupt assistive technology. Avoid harmful flashing. Distinguish focus visibility and general contrast from high-contrast theme implementation, but test interactions between them.

## Product completeness
- Include accessible help, support, documentation, generated/exported files, embedded web content and multimedia when present. Authoring tools and closed-functionality systems require separate EN applicability analysis.
- Verify third-party controls in actual installed versions before adding wrappers or custom accessibility mechanisms. Prefer supported fixes and preserve performance, virtualization, lifecycle management and business behavior.
