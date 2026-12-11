# Contributing

Contributions that improve real user outcomes, portability, correctness and maintainability are welcome.

## Before opening a pull request

1. Check existing issues and agree on the scope of substantial changes.
2. Fork the repository, create a focused branch and use English for skill instructions, documentation, issues and commit messages.
3. Keep each skill self-contained and compatible with the [Agent Skills specification](https://agentskills.io/specification). Use references for detail rather than copying long instructions into every `SKILL.md`.
4. Preserve established behavior and avoid adding agent-specific metadata or runtime dependencies without a clear, documented reason.
5. Prefer independently written guidance and original examples. Attribute external inspiration and do not submit third-party content or standards text without permission to redistribute it.
6. For accessibility changes, cite authoritative sources, record the edition and verification date, distinguish legal applicability from engineering recommendations, and never invent normative clauses or test results.
7. Run the checks below and describe what was not tested.

## Local checks

```sh
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
```

On Windows, the same test discovery command also runs the native installer contract against available Windows PowerShell and PowerShell 7 executables. CI requires both engines. Installer changes must preserve the shared fingerprint format and verify update, uninstall, dry-run, conflict preservation, legacy migration and cross-installer compatibility. Do not test against actual user skill directories.

Use [manual smoke tests](examples/smoke-tests.md) when changing skill behavior. Where available, record the agent, model, version, prompt, observed result and limitations. Never use private source code, credentials or production data in public examples or issue reports.

## Pull requests

Explain the problem, affected skills, approach, evidence, test results and limitations. Add a changelog entry for noteworthy changes. Keep unrelated refactoring out of the pull request.

By contributing, you agree to license the independently authored material you have the right to submit under the project's [MIT License](LICENSE). Third-party materials retain their own terms.
