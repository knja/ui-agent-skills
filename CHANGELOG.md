# Changelog

Notable changes to this project are documented here. Version numbers describe the skill collection, not the editions of referenced standards.

## [Unreleased]

## [2.1.1] - 2026-12-11

- Compute file SHA-256 hashes directly with .NET cryptography instead of depending on `Get-FileHash` module discovery in Windows PowerShell 5.1.
- Preserve the existing fingerprint format and compatibility with Python, including binary file contents and Unicode paths.
- Correct the project-scope test to check for global agent directories rather than unrelated PowerShell-created `AppData` directories.
- Add a cross-installer regression test for binary files, Unicode filenames and empty directories on both Windows PowerShell engines.

## [2.1.0] - 2026-12-11

- Add explicit update and uninstall modes to both dependency-free installers, with dry-run and agent/scope selection.
- Track identical and newly installed skills using interoperable SHA-256 tree fingerprints.
- Recognize legacy installations through exact package matches or a trusted previous package baseline. Preserve modified and unknown skills.
- Stage individual changes with rollback attempts and preserve recovery files after interrupted operations.
- Extend the shared test contract for update, uninstall, legacy migration, conflicts and cross-installer compatibility.

- Add a native, dependency-free PowerShell installer for Windows PowerShell 5.1 and PowerShell 7.
- Preserve user and project scopes, agent selection, dry-run behavior, and existing modified skills.
- Verify staged copies with SHA-256 before moving them into place without overwriting existing destinations.
- Extend Windows CI with shared installer contract tests and Windows-specific cases.
- Document Windows installation and execution-policy troubleshooting.

## [2.0.0] - 2026-12-08

- Add repository maintenance instructions for Codex and Claude Code.
- Add skill metadata and local link validation, installer regression tests, and CI configuration.
- Add contribution guidelines, issue templates, an MIT license for independently authored contributions, and clearer source attribution.
- Improve installation, usage and accessibility documentation.

- Expand accessibility guidance for web, desktop, mobile and hybrid applications.
- Add a European and German standards baseline, universal requirements, platform-specific references including WPF, and evidence-based audit reporting.
- Distinguish technical development targets from legal and contractual applicability.
- Integrate accessibility guidance into frontend design and UI review.

## [1.0.0]

- Introduce five portable skills: frontend-design, ui-review, ux-writing, design-system and accessibility.
- Provide a shared installer and example prompts for Codex and Claude Code.

Historical entries describe the package versions; they do not imply that Git tags or GitHub Releases have already been published.
