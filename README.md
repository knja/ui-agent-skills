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

### Windows (PowerShell, no Python required)

Open Windows PowerShell 5.1 or PowerShell 7. Clone the repository (or download and extract the release archive), then run:

```powershell
git clone https://github.com/knja/ui-agent-skills.git
Set-Location ui-agent-skills
.\install.ps1 -DryRun
.\install.ps1
```

If Windows blocks a downloaded script, review its contents before unblocking it with `Unblock-File -LiteralPath .\install.ps1`, where your organization's execution policy permits it. If the effective policy is `Restricted`, and organizational policy allows it, you can invoke a separate process with a process-only policy instead of changing machine-wide settings:

```powershell
powershell.exe -NoProfile -ExecutionPolicy RemoteSigned -File .\install.ps1 -DryRun
powershell.exe -NoProfile -ExecutionPolicy RemoteSigned -File .\install.ps1
```

Group Policy takes precedence. If scripts remain prohibited, use manual installation or consult your administrator.

The native installer needs no Python, GitHub CLI, additional PowerShell modules or administrator privileges for writable user/project directories. Git is optional when using a release archive.

```powershell
.\install.ps1 -Agent codex
.\install.ps1 -Agent claude
.\install.ps1 -Scope project -Project 'C:\Projects\MyApp' -DryRun
.\install.ps1 -Scope project -Project 'C:\Projects\MyApp'
Get-Help .\install.ps1 -Full
```

### Linux, macOS and optional Python installation on Windows

```sh
git clone https://github.com/knja/ui-agent-skills.git
cd ui-agent-skills
python3 install.py --dry-run
python3 install.py
```

The Python installer uses only the standard library. On Windows, use `py -3` instead of `python3` if needed. The skills themselves require no external dependencies.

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

### Update installed skills

Get the desired release first (`git pull --ff-only` on the intended branch, or download and extract a release archive). Updates use the local package; the installer does not fetch files or contact GitHub.

Windows (no Python required):

```powershell
.\install.ps1 -Update -DryRun
.\install.ps1 -Update
.\install.ps1 -Update -Agent codex -Scope project -Project 'C:\Projects\MyApp'
```

Linux, macOS or Python on Windows:

```sh
python3 install.py --update --dry-run
python3 install.py --update
python3 install.py --update --agent codex --scope project --project /path/to/your/repo
```

Update synchronizes verified, unmodified package skills and installs missing package skills. A normal installation still never replaces differing existing folders. Both operations recognize identical folders and record their content fingerprint if not already tracked.

### Uninstall skills

```powershell
.\install.ps1 -Uninstall -DryRun
.\install.ps1 -Uninstall
.\install.ps1 -Uninstall -Agent claude -Scope project -Project 'C:\Projects\MyApp'
```

```sh
python3 install.py --uninstall --dry-run
python3 install.py --uninstall
python3 install.py --uninstall --agent claude --scope project --project /path/to/your/repo
```

Uninstall removes only verified skills whose names are in the local package, within the selected agent and scope. Missing skills are skipped. Unrelated skills, agent configuration, project instructions, and parent directories are not removed. Update and uninstall are mutually exclusive. Both default to user scope and both agents; select the same scope and project path used during installation.

### Safety, legacy installations and conflicts

The installers share a per-skill SHA-256 fingerprint format, recorded in `.agents/.ui-agent-skills-state/` or `.claude/.ui-agent-skills-state/` at the chosen scope. It covers file contents, relative paths and empty directories, not permissions or timestamps. Python and PowerShell can manage each other's installations. Do not edit these records to bypass protection.

- Differing tracked folders, extra files, linked skill content and invalid state are preserved. No force option is provided. An explicit baseline cannot override a recorded fingerprint.
- Older installations without records can be recognized by exact equality with the current package. To recognize an older version with differing content, provide the original, trusted package root (the directory containing `skills/`), not the installed skill directory. Keep the original line endings and file contents.
- Dry-run performs no writes, including state adoption. Exit status 1 reports conflicts or errors; other safe skills may still have been processed. Exit status 0 means no conflicts were detected. Invalid arguments may have a separate nonzero exit status.
- Before modifying an installation, back up local customizations. Review and merge conflicts manually; move backed-up copies outside agent discovery directories. No automatic three-way merge is attempted.

For example, to migrate an older release without records:

```powershell
.\install.ps1 -Update -Baseline 'C:\Downloads\ui-agent-skills-2.0.0' -DryRun
.\install.ps1 -Update -Baseline 'C:\Downloads\ui-agent-skills-2.0.0'
```

```sh
python3 install.py --update --baseline /path/to/ui-agent-skills-2.0.0 --dry-run
python3 install.py --update --baseline /path/to/ui-agent-skills-2.0.0
```

The baseline option also works with uninstall. It is not required for tracked installations or exact current-package matches.

Each changed skill is staged, verified and swapped individually. Existing content is moved into a temporary recovery directory under the state directory before replacement or removal. Handled failures attempt rollback. If interrupted or if rollback/cleanup fails, preserve any `.transaction-*` or `.state-*` entries and inspect them before retrying; the installer refuses to start new operations for that agent while these entries exist. Restore the correct skill and matching state from trusted backups as needed. This is not a transaction across all skills or agents. Do not run installers concurrently or edit target folders during an operation. Use trusted local package and destination paths; the checks are not a security sandbox.

Restart running agent sessions after changing installed skills.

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

The GitHub Actions workflow checks skill metadata, local inline Markdown links and Python installer install, update and uninstall behavior on Linux, Windows and macOS. On Windows it also runs the native installer contract against Windows PowerShell 5.1 and PowerShell 7, including cross-installer state compatibility. The test runner uses Python; installing the skills with PowerShell does not. These checks do not test real Codex or Claude Code sessions, visual quality, accessibility conformance or live external links. See [manual smoke tests](examples/smoke-tests.md) and [contributing guidelines](CONTRIBUTING.md). Changes are documented in the [changelog](CHANGELOG.md).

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
