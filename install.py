#!/usr/bin/env python3
"""Install, update or uninstall portable UI Agent Skills safely."""
import argparse
import base64
import hashlib
import os
import re
import shutil
import stat
import tempfile
from pathlib import Path

STATE = '.ui-agent-skills-state'


def linked(path):
    info = path.lstat()
    return path.is_symlink() or bool(getattr(info, 'st_file_attributes', 0) & 0x400)


def present(path):
    try:
        path.lstat()
        return True
    except FileNotFoundError:
        return False


def safe_dir(path):
    if present(path) and (linked(path) or not path.is_dir()):
        raise ValueError(f'Not a regular directory: {path}')


def tree_hash(root):
    safe_dir(root)
    if not root.is_dir():
        raise ValueError(f'Missing skill directory: {root}')
    records = []
    pending = [root]
    while pending:
        for item in pending.pop().iterdir():
            if linked(item):
                raise ValueError(f'Linked content: {item}')
            mode = item.lstat().st_mode
            key = base64.b64encode(item.relative_to(root).as_posix().encode('utf-8')).decode('ascii')
            if stat.S_ISDIR(mode):
                pending.append(item)
                value = 'directory'
            elif stat.S_ISREG(mode):
                with item.open('rb') as stream:
                    digest = hashlib.sha256()
                    for block in iter(lambda: stream.read(1024 * 1024), b''):
                        digest.update(block)
                value = 'file:' + digest.hexdigest()
            else:
                raise ValueError(f'Unsupported entry: {item}')
            records.append(key + ':' + value)
    return hashlib.sha256('\n'.join(sorted(records)).encode('ascii')).hexdigest()


def read_state(path):
    if not present(path):
        return None
    if linked(path) or not path.is_file():
        raise ValueError(f'Unsafe state file: {path}')
    value = path.read_text(encoding='ascii').strip()
    if not re.fullmatch('[0-9a-f]{64}', value):
        raise ValueError(f'Invalid state file: {path}')
    return value


def write_state(path, digest):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, filename = tempfile.mkstemp(prefix='.state-', dir=path.parent)
    tmp = Path(filename)
    try:
        with os.fdopen(fd, 'w', encoding='ascii', newline='\n') as stream:
            stream.write(digest + '\n')
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def change_skill(folder, target, state, expected, actual, action):
    # The backup is outside skill discovery roots. Never discard it if rollback fails.
    state.parent.mkdir(parents=True, exist_ok=True)
    target.parent.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix='.transaction-', dir=state.parent))
    stage, backup = work / 'new', work / 'old'
    moved_old = moved_new = committed = False
    try:
        if action != 'UNINSTALL':
            shutil.copytree(folder, stage, symlinks=True)
            if tree_hash(stage) != expected:
                raise ValueError('Staged copy verification failed')
        if actual is not None:
            if tree_hash(target) != actual:
                raise ValueError('Destination changed during operation')
            target.rename(backup)
            moved_old = True
        if action != 'UNINSTALL':
            if present(target):
                raise ValueError('Destination already exists')
            stage.rename(target)
            moved_new = True
            write_state(state, expected)
        else:
            state.unlink(missing_ok=True)
        committed = True
    except Exception:
        try:
            if moved_new:
                target.rename(stage)
            if moved_old:
                if present(target):
                    raise ValueError('Destination occupied during rollback')
                backup.rename(target)
        except Exception as rollback_error:
            raise RuntimeError(f'Rollback failed; preserve recovery files at {work}: {rollback_error}') from rollback_error
        shutil.rmtree(work)
        raise
    finally:
        if committed:
            try:
                shutil.rmtree(work)
            except OSError as error:
                raise RuntimeError(f'Operation committed; cleanup failed. Recovery files: {work}: {error}') from error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--agent', choices=['both', 'codex', 'claude'], default='both')
    parser.add_argument('--scope', choices=['user', 'project'], default='user')
    parser.add_argument('--project', type=Path, default=Path.cwd(), help='Project root for project scope')
    parser.add_argument('--dry-run', action='store_true')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--update', action='store_true', help='Synchronize unmodified installed skills and install missing skills')
    mode.add_argument('--uninstall', action='store_true', help='Remove only verified package skills')
    parser.add_argument('--baseline', type=Path, help='Trusted previous package root (contains skills/), for legacy installations')
    args = parser.parse_args()
    if args.baseline and not (args.update or args.uninstall):
        parser.error('--baseline requires --update or --uninstall')
    base = Path.home() if args.scope == 'user' else args.project.absolute()
    source = Path(__file__).resolve().parent / 'skills'
    safe_dir(base)
    safe_dir(source)
    folders = sorted(p for p in source.iterdir() if (p / 'SKILL.md').is_file())
    if not folders:
        raise ValueError(f'No skills found in {source}')
    expected = {p.name: tree_hash(p) for p in folders}
    baseline = args.baseline.absolute() / 'skills' if args.baseline else None
    if baseline:
        safe_dir(baseline.parent)
        safe_dir(baseline)
        if not baseline.is_dir():
            raise ValueError(f'Baseline skills directory missing: {baseline}')
    agents = ['codex', 'claude'] if args.agent == 'both' else [args.agent]
    conflicts = 0
    for agent in agents:
        agent_root = base / ('.agents' if agent == 'codex' else '.claude')
        dest = agent_root / 'skills'
        state_root = agent_root / STATE
        for path in (agent_root, dest, state_root):
            safe_dir(path)
        if state_root.is_dir() and any(p.name.startswith(('.transaction-', '.state-')) for p in state_root.iterdir()):
            raise ValueError(f'Interrupted operation; inspect recovery files in {state_root} before retrying')
        for folder in folders:
            target = dest / folder.name
            state = state_root / (folder.name + '.sha256')
            try:
                recorded = read_state(state)
                actual = tree_hash(target) if present(target) else None
                wanted = expected[folder.name]
                if actual is None:
                    if args.uninstall:
                        print(f'ABSENT {target}')
                        if not args.dry_run and recorded is not None:
                            state.unlink()
                        continue
                    action = 'INSTALL'
                else:
                    # No state means a legacy install. Exact current content or a
                    # user-supplied trusted previous package establishes a baseline.
                    trusted = recorded
                    if trusted is None:
                        if actual == wanted:
                            trusted = wanted
                        elif baseline and present(baseline / folder.name):
                            trusted = tree_hash(baseline / folder.name)
                    if actual != trusted or (not args.update and not args.uninstall and actual != wanted):
                        print(f'SKIP existing (different): {target}')
                        conflicts += 1
                        continue
                    if args.uninstall:
                        action = 'UNINSTALL'
                    elif actual == wanted:
                        print(f'UNCHANGED {target}')
                        if recorded is None and not args.dry_run:
                            write_state(state, wanted)
                        continue
                    else:
                        action = 'UPDATE'
                print(f'{"WOULD " if args.dry_run else ""}{action} {target}')
                if not args.dry_run:
                    change_skill(folder, target, state, wanted, actual, action)
            except (OSError, ValueError, RuntimeError) as error:
                print(f'ERROR {target}: {error}')
                conflicts += 1
    if conflicts:
        print('Some skills were preserved or could not be processed. Review conflicts and errors.')
    return int(bool(conflicts))


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, ValueError, RuntimeError) as error:
        print(f'ERROR: {error}')
        raise SystemExit(1)
