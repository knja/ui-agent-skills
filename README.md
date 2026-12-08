# UI Agent Skills v2.0 — Codex + Claude Code

Five portable, English-language Agent Skills for UI engineering, including platform-independent accessibility with European and German standards. No external dependencies for the skills; the optional installer uses Python 3 standard library only.

## Install

From the extracted package directory:

```sh
python3 install.py --dry-run
python3 install.py
```

This copies all five skills into `~/.agents/skills/` (Codex) and `~/.claude/skills/` (Claude Code). Existing differing skill folders are skipped, not overwritten. Identical folders are reported as unchanged. A conflict results in a nonzero exit status; review and merge manually. On Windows use `py -3` instead of `python3` if needed.

Project-only installation (run from the package or specify its installer path):

```sh
python3 install.py --scope project --project /path/to/your/repo
```

Choose one tool with `--agent codex` or `--agent claude`. Restart the agent session if new skills do not appear. You can also manually copy individual folders from `skills/` into the corresponding target directory.

## Update from v1

The installer deliberately does not overwrite differing folders. If already installed, back up and review/merge changed skill folders (especially accessibility, frontend-design and ui-review) in each target, or move old folders outside skill discovery roots and rerun the installer. Preserve local customizations. New installs need no special flags.

## Accessibility v2

EN 301 549 is the primary technical target for EU/German projects, with applicable WCAG 2.2 A/AA requirements. Verify legal and contractual applicability and Official Journal citation separately. The accessibility skill includes universal, web, native, WPF, verification, audit and EU/German standards references. The WPF project brief supplied by the user informed the general rules and optional WPF adapter; its project-specific constraints are not applied globally. See [standards and sources](skills/accessibility/references/standards-eu-de.md) for the dated baseline.

## Invoke

| Skill | Codex | Claude Code |
| --- | --- | --- |
| Frontend | `$frontend-design` | `/frontend-design` |
| Review | `$ui-review` | `/ui-review` |
| Copy | `$ux-writing` | `/ux-writing` |
| System | `$design-system` | `/design-system` |
| Accessibility | `$accessibility` | `/accessibility` |

Example: `$frontend-design Implement the settings screen using existing components.` In Claude Code replace `$frontend-design` with `/frontend-design`. For a separate review: `$ui-review Review the changed screens. Report findings without editing.`

Skills may also be selected automatically based on their descriptions. They are guidance, not a guarantee of behavior. The five skills have distinct triggers and can be used together. No additional MCP tools, hooks, permissions or agent-specific frontmatter are required. Browser and accessibility tools are optional; the skills instruct the agent to disclose unavailable checks.

## Optional repository instructions

See `examples/project-instructions.md` for a small shared snippet to append to existing `AGENTS.md` and `CLAUDE.md` if you want to encourage skill selection for UI work. The installer does not change those files.

## Evaluation

See `examples/smoke-tests.md` for suggested manual agent tests. File layout, YAML metadata, local reference links and installer behavior were checked during packaging. Live Codex and Claude Code sessions were not run.

## Sources

- Inspiration: [LLM UI Smells by birep](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb). The rules and examples here are independently written, with additional engineering guidance.
- [Agent Skills specification](https://agentskills.io/specification)
- [Codex skills documentation](https://developers.openai.com/codex/skills)
- [Claude Code skills documentation](https://code.claude.com/docs/en/skills)
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
