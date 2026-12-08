#!/usr/bin/env python3
"""Check this repository's skill layout, YAML metadata and local inline links."""
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^\s()]+)\)")
REQUIRED = {"frontend-design", "ui-review", "ux-writing", "design-system", "accessibility"}


def validate(root: Path) -> list[str]:
    errors = []
    skill_root = root / "skills"
    folders = sorted(p for p in skill_root.iterdir() if p.is_dir()) if skill_root.is_dir() else []
    for missing in sorted(REQUIRED - {p.name for p in folders}):
        errors.append(f"Missing required skill: {missing}")
    for folder in folders:
        skill = folder / "SKILL.md"
        if not skill.is_file():
            errors.append(f"Missing {skill.relative_to(root)}")
            continue
        content = skill.read_text(encoding="utf-8")
        parts = content.splitlines()
        try:
            if not parts or parts[0] != "---":
                raise ValueError("missing opening YAML delimiter")
            end = parts.index("---", 1)
            metadata = yaml.safe_load("\n".join(parts[1:end]))
            if not isinstance(metadata, dict):
                raise ValueError("frontmatter must be a mapping")
            name = metadata.get("name")
            description = metadata.get("description")
            if not isinstance(name, str) or not NAME.fullmatch(name) or len(name) > 64 or name != folder.name:
                raise ValueError("name must match directory and be 1–64 lowercase letters, digits or single hyphens")
            if not isinstance(description, str) or not description.strip() or len(description) > 1024:
                raise ValueError("description must contain 1–1024 characters")
            if not "\n".join(parts[end + 1:]).strip():
                raise ValueError("missing skill instructions")
        except (ValueError, yaml.YAMLError) as exc:
            errors.append(f"{skill.relative_to(root)}: {exc}")
    documents = sorted(skill_root.rglob("*.md")) + sorted(root.glob("*.md")) + sorted((root / "examples").rglob("*.md"))
    for document in documents:
        for number, line in enumerate(document.read_text(encoding="utf-8").splitlines(), 1):
            for match in LINK.finditer(line):
                link = urlsplit(match.group(1))
                if link.scheme or link.netloc or not link.path:
                    continue
                target = (document.parent / unquote(link.path)).resolve()
                if not target.is_relative_to(root.resolve()) or not target.exists():
                    errors.append(f"{document.relative_to(root)}:{number}: invalid local link {match.group(1)}")
                elif document.is_relative_to(skill_root):
                    owner = skill_root / document.relative_to(skill_root).parts[0]
                    if not target.is_relative_to(owner.resolve()):
                        errors.append(f"{document.relative_to(root)}:{number}: local skill link escapes its installable folder")
    return errors


if __name__ == "__main__":
    issues = validate(ROOT)
    if issues:
        print("\n".join(issues))
        raise SystemExit(1)
    count = len(list((ROOT / "skills").glob("*/SKILL.md")))
    print(f"Validated {count} skills and local inline Markdown links.")
