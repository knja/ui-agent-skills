"""Exercise the actual installer in isolated temporary directories."""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INSTALLER = ROOT / "install.py"
SOURCE = ROOT / "skills"
SKILLS = sorted(p.parent.name for p in SOURCE.glob("*/SKILL.md"))


def snapshot(path):
    return {p.relative_to(path).as_posix(): p.read_bytes() for p in path.rglob("*") if p.is_file()}


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.project = self.root / "project"
        self.project.mkdir()
        self.home = self.root / "home"
        self.home.mkdir()
        self.env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home))

    def run_installer(self, *args, user_scope=False):
        scope = [] if user_scope else ["--scope", "project", "--project", str(self.project)]
        return subprocess.run([sys.executable, str(INSTALLER), *scope, *args], cwd=self.root,
                              env=self.env, capture_output=True, text=True, timeout=60)

    def assert_ok(self, result):
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def assert_installed(self, root, agent):
        dest = root / agent / "skills"
        self.assertEqual(sorted(p.name for p in dest.iterdir()), SKILLS)
        for skill in SKILLS:
            self.assertEqual(snapshot(dest / skill), snapshot(SOURCE / skill))

    def test_project_install_both(self):
        self.assert_ok(self.run_installer())
        self.assert_installed(self.project, ".agents")
        self.assert_installed(self.project, ".claude")
        self.assertEqual(list(self.home.iterdir()), [])

    def test_default_user_install_both(self):
        self.assert_ok(self.run_installer(user_scope=True))
        self.assert_installed(self.home, ".agents")
        self.assert_installed(self.home, ".claude")
        self.assertEqual(list(self.project.iterdir()), [])

    def test_codex_only(self):
        self.assert_ok(self.run_installer("--agent", "codex"))
        self.assert_installed(self.project, ".agents")
        self.assertFalse((self.project / ".claude").exists())

    def test_claude_only(self):
        self.assert_ok(self.run_installer("--agent", "claude"))
        self.assert_installed(self.project, ".claude")
        self.assertFalse((self.project / ".agents").exists())

    def test_dry_run_changes_nothing(self):
        result = self.run_installer("--dry-run")
        self.assert_ok(result)
        self.assertEqual(result.stdout.count("WOULD INSTALL"), 2 * len(SKILLS))
        self.assertEqual(list(self.project.iterdir()), [])

    def test_identical_reinstall(self):
        self.assert_ok(self.run_installer())
        before = snapshot(self.project)
        result = self.run_installer()
        self.assert_ok(result)
        self.assertEqual(result.stdout.count("UNCHANGED"), 2 * len(SKILLS))
        self.assertEqual(snapshot(self.project), before)

    def test_modified_skill_is_preserved(self):
        self.assert_ok(self.run_installer())
        changed = self.project / ".agents" / "skills" / SKILLS[0] / "SKILL.md"
        changed.write_text("local customization\n", encoding="utf-8")
        before = snapshot(self.project)
        result = self.run_installer()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("SKIP existing (different)", result.stdout)
        self.assertEqual(snapshot(self.project), before)

    def test_dry_run_reports_conflict_without_changes(self):
        target = self.project / ".agents" / "skills" / SKILLS[0]
        target.mkdir(parents=True)
        (target / "local.txt").write_text("preserve me", encoding="utf-8")
        before = snapshot(self.project)
        result = self.run_installer("--dry-run")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertEqual(snapshot(self.project), before)
        self.assertFalse((self.project / ".claude").exists())


if __name__ == "__main__":
    unittest.main()
