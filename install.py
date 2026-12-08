#!/usr/bin/env python3
"""Install portable skills without replacing existing skill folders."""
import argparse
import filecmp
import shutil
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--agent', choices=['both', 'codex', 'claude'], default='both')
parser.add_argument('--scope', choices=['user', 'project'], default='user')
parser.add_argument('--project', type=Path, default=Path.cwd(), help='Project root for project scope')
parser.add_argument('--dry-run', action='store_true')
args = parser.parse_args()
base = Path.home() if args.scope == 'user' else args.project.resolve()
source = Path(__file__).resolve().parent / 'skills'
agents = ['codex', 'claude'] if args.agent == 'both' else [args.agent]
conflicts = []

def same_tree(a, b):
    if b.is_symlink() or not b.is_dir():
        return False
    entries_a = {p.relative_to(a) for p in a.rglob('*')}
    entries_b = {p.relative_to(b) for p in b.rglob('*')}
    return entries_a == entries_b and all(
        not (b / p).is_symlink() and ((a / p).is_dir() and (b / p).is_dir() or
        (a / p).is_file() and (b / p).is_file() and filecmp.cmp(a / p, b / p, shallow=False))
        for p in entries_a)

for agent in agents:
    dest = base / ('.agents' if agent == 'codex' else '.claude') / 'skills'
    for folder in sorted(source.iterdir()):
        if not (folder / 'SKILL.md').is_file():
            continue
        target = dest / folder.name
        if target.exists() or target.is_symlink():
            if same_tree(folder, target):
                print(f'UNCHANGED {target}')
            else:
                print(f'SKIP existing (different): {target}')
                conflicts.append(target)
            continue
        print(f'{"WOULD INSTALL" if args.dry_run else "INSTALL"} {target}')
        if not args.dry_run:
            dest.mkdir(parents=True, exist_ok=True)
            shutil.copytree(folder, target)
if conflicts:
    print('Existing skills were preserved. Review conflicts and merge or rename manually.')
    raise SystemExit(1)
