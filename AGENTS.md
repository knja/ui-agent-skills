# Repository instructions

This repository maintains portable UI engineering Agent Skills for Codex and Claude Code. Its primary artifacts are instructions, not a running UI application.

## Working rules

- Use English for repository content, comments and commit messages.
- Read the affected `SKILL.md` and relevant references before making changes.
- Keep skills portable, concise and self-contained. Keep detailed platform guidance in relative reference files within the owning skill folder.
- Follow the Agent Skills specification; ensure the skill name matches its directory and the description explains both purpose and trigger conditions.
- Preserve the default installer's no-overwrite behavior. Update and uninstall may only change verified, unmodified package skills; preserve conflicts and unrelated content. Maintain user/project scopes, dry-run, legacy baseline migration and the shared fingerprint format. Do not modify real user skill installations in tests.
- Keep both installers dependency-free. Maintain behavioral parity between `install.py` and `install.ps1`; the latter must remain compatible with Windows PowerShell 5.1 and PowerShell 7. Development-only validation dependencies belong in `requirements-dev.txt`.
- Attribute the original birep Gist and other sources. Do not copy third-party prose or licensed standards text without permission.
- For accessibility, separate legal and contractual applicability from technical targets; use current authoritative evidence and date the research. Never assert full compliance without adequate evidence.
- Do not claim runtime agent or accessibility tests were performed unless actually executed.
- Keep changes scoped; update documentation, tests and changelog where relevant. Do not commit credentials, private project documents or personal information.

## Verification

```sh
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
```

Use `examples/smoke-tests.md` for real agent evaluations when available. Report missing tools and unperformed checks. Static metadata and installer checks do not prove agent effectiveness or accessibility compliance.
