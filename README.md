# UI Agent Skills

[![Validate skills](https://github.com/knja/ui-agent-skills/actions/workflows/validate-skills.yml/badge.svg)](https://github.com/knja/ui-agent-skills/actions/workflows/validate-skills.yml)

Reusable, English-language Agent Skills for Codex and Claude Code. Build, review and maintain user interfaces across web, desktop and mobile, with platform-independent accessibility guidance for European, German and international requirements.

The skills are framework-independent. They prioritize real user tasks, existing design systems, accessible interaction and evidence-based verification over generic AI-generated aesthetics.

## Available skills

| Skill | Purpose |
| --- | --- |
| [frontend-design](skills/frontend-design/SKILL.md) | Build and refactor intentional, production-quality interfaces. |
| [ui-review](skills/ui-review/SKILL.md) | Review UI quality, identify usability issues and remove unnecessary decoration. |
| [ux-writing](skills/ux-writing/SKILL.md) | Write clear, accessible and localization-aware interface copy. |
| [design-system](skills/design-system/SKILL.md) | Maintain reusable components, tokens and visual consistency. |
| [accessibility](skills/accessibility/SKILL.md) | Design, audit, implement and verify accessible software across platforms. |

## Quick start

```sh
git clone https://github.com/knja/ui-agent-skills.git
cd ui-agent-skills
python3 install.py --dry-run
python3 install.py
```

The optional installer requires Python 3 and uses only its standard library. The skills themselves require no external dependencies. On Windows, use `py -3` instead of `python3` if needed.

By default, the installer copies all five skills into both user-level discovery directories:

| Agent | User-level path | Project-level path |
| --- | --- | --- |
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |

Install into a specific project or only for one agent:

```sh
python3 install.py --scope project --project /path/to/your/repo
python3 install.py --agent codex
python3 install.py --agent claude
```

You can also copy individual folders from `skills/` manually. Restart agent sessions if new skills do not appear. For optional instructions encouraging automatic skill selection in your own project, see [project instructions](examples/project-instructions.md). The installer does not change `AGENTS.md` or `CLAUDE.md`.

### Updating an existing installation

The installer never overwrites a differing existing skill folder. Identical folders are reported as unchanged; differing folders are skipped and cause a nonzero exit status. Back up existing skills, review and merge the changes or move old folders outside the discovery roots before reinstalling. Preserve local customizations. New installations require no special update flags.

## Usage

| Skill | Codex | Claude Code |
| --- | --- | --- |
| Frontend design | `$frontend-design` | `/frontend-design` |
| UI review | `$ui-review` | `/ui-review` |
| UX writing | `$ux-writing` | `/ux-writing` |
| Design system | `$design-system` | `/design-system` |
| Accessibility | `$accessibility` | `/accessibility` |

For example, in Codex:

```text
$frontend-design Implement the settings screen using existing components.
$ui-review Review the changed screens. Report findings without editing.
$accessibility Audit keyboard and screen reader support. Do not edit files.
```

In Claude Code, use the corresponding slash commands. Agents may also select skills automatically based on their descriptions. Skills are guidance, not a guarantee of agent behavior. No additional MCP tools, hooks, permissions or agent-specific frontmatter are required. Browser and accessibility tools are optional; agents should explicitly report unavailable checks.

## Accessibility

EN 301 549 is the primary technical target for EU/German projects, alongside applicable WCAG 2.2 A/AA requirements. Determine the legally or contractually applicable edition separately. Verify scope, exemptions, national implementation and relevant Official Journal citations at the time of each assessment.

The accessibility skill separates universal requirements from web, native software and WPF-specific guidance. It also covers testing, audit reporting and standards, including the European Accessibility Act (EAA), Web Accessibility Directive (WAD), BFSG, BFSGV, BGG, BITV 2.0, WCAG2ICT and complementary ISO guidance.

See the [dated standards baseline and official sources](skills/accessibility/references/standards-eu-de.md). Automated checks and these skills do not establish legal conformity, replace a complete accessibility assessment or guarantee accessible outcomes.

## Validation and contributions

```sh
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
```

The GitHub Actions workflow checks skill metadata, local inline Markdown links and installer behavior. These checks do not test real Codex or Claude Code sessions, visual quality, accessibility conformance or live external links. See [manual smoke tests](examples/smoke-tests.md) and [contributing guidelines](CONTRIBUTING.md). Changes are documented in the [changelog](CHANGELOG.md).

## Acknowledgements

The original inspiration for the UI design and review guidance is [LLM UI Smells & How to Avoid Them](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb) by [birep](https://github.com/birep). Thank you for articulating the problem of unmotivated UI decoration. This project translates those ideas into independently written, reusable Agent Skills and extends them with software engineering, design-system, UX writing and accessibility guidance.

Additional references:

- [Agent Skills specification](https://agentskills.io/specification)
- [Codex skills documentation](https://developers.openai.com/codex/skills)
- [Claude Code skills documentation](https://code.claude.com/docs/en/skills)
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [European and German accessibility sources](skills/accessibility/references/standards-eu-de.md)

This is an independent project and is not affiliated with or endorsed by birep, OpenAI, Anthropic or any standards organization.

## License

Independently authored repository contributions are available under the [MIT License](LICENSE), to the extent the contributors have rights to license them. Referenced third-party materials, standards, trademarks and the original Gist are not relicensed by this project and remain subject to their own terms.
