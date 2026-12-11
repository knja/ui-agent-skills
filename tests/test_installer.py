"""Exercise the actual installer in isolated temporary directories."""
import os
import shutil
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
        self.package = ROOT
        self.env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home))

    def run_installer(self, *args, user_scope=False):
        scope = [] if user_scope else ["--scope", "project", "--project", str(self.project)]
        return subprocess.run([sys.executable, str(self.package / INSTALLER.name), *scope, *args], cwd=self.root,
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
        # PowerShell can create AppData on startup even with -NoProfile.
        # Project scope must not create either global agent or its state directory.
        for agent in (".agents", ".claude"):
            self.assertFalse((self.home / agent).exists())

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


    def new_package(self):
        self.package = self.root / "new package"
        self.package.mkdir()
        for name in ("install.py", "install.ps1"):
            shutil.copyfile(ROOT / name, self.package / name)
        shutil.copytree(SOURCE, self.package / "skills")
        changed = self.package / "skills" / SKILLS[0] / "SKILL.md"
        changed.write_bytes(changed.read_bytes() + b"\nNew release fixture.\n")
        return self.package / "skills" / SKILLS[0]

    def target(self, agent=".agents"):
        return self.project / agent / "skills" / SKILLS[0]

    def state(self, agent=".agents"):
        return self.project / agent / ".ui-agent-skills-state" / (SKILLS[0] + ".sha256")

    def test_update_changes_verified_skill_and_is_idempotent(self):
        self.assert_ok(self.run_installer())
        new = self.new_package()
        before = snapshot(self.project)
        dry = self.run_installer("--update", "--dry-run")
        self.assert_ok(dry)
        self.assertIn("WOULD UPDATE", dry.stdout)
        self.assertEqual(snapshot(self.project), before)
        self.assert_ok(self.run_installer("--update"))
        self.assertEqual(snapshot(self.target()), snapshot(new))
        self.assertEqual(snapshot(self.target(".claude")), snapshot(new))
        before = snapshot(self.project)
        self.assert_ok(self.run_installer("--update"))
        self.assertEqual(snapshot(self.project), before)

    def test_update_preserves_modified_and_updates_other_agent(self):
        self.assert_ok(self.run_installer())
        local = self.target() / "local.txt"
        local.write_text("keep", encoding="utf-8")
        before = snapshot(self.target())
        new = self.new_package()
        result = self.run_installer("--update")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertEqual(snapshot(self.target()), before)
        self.assertEqual(snapshot(self.target(".claude")), snapshot(new))

    def test_uninstall_dry_run_and_only_selected_agent(self):
        self.assert_ok(self.run_installer())
        unrelated = self.target().parent / "unrelated-skill"
        unrelated.mkdir()
        (unrelated / "SKILL.md").write_text("unrelated", encoding="utf-8")
        before = snapshot(self.project)
        result = self.run_installer("--uninstall", "--dry-run", "--agent", "codex")
        self.assert_ok(result)
        self.assertIn("WOULD UNINSTALL", result.stdout)
        self.assertEqual(snapshot(self.project), before)
        self.assert_ok(self.run_installer("--uninstall", "--agent", "codex"))
        self.assertEqual(list(self.target().parent.iterdir()), [unrelated])
        self.assertFalse(self.state().exists())
        self.assert_installed(self.project, ".claude")
        self.assert_ok(self.run_installer("--uninstall", "--agent", "codex"))

    def test_uninstall_preserves_modified_skill_and_removes_other_skills(self):
        self.assert_ok(self.run_installer())
        (self.target() / "extra.txt").write_text("keep", encoding="utf-8")
        before = snapshot(self.target())
        result = self.run_installer("--uninstall")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertEqual(snapshot(self.target()), before)
        self.assertTrue(self.state().exists())
        self.assertEqual(list(self.target().parent.iterdir()), [self.target()])
        self.assertEqual(list(self.target(".claude").parent.iterdir()), [])

    def test_legacy_update_requires_matching_baseline_if_different(self):
        shutil.copytree(SOURCE / SKILLS[0], self.target())
        before = snapshot(self.target())
        new = self.new_package()
        result = self.run_installer("--update", "--agent", "codex")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertEqual(snapshot(self.target()), before)
        self.assertFalse(self.state().exists())
        self.assert_ok(self.run_installer("--update", "--agent", "codex", "--baseline", str(ROOT)))
        self.assertEqual(snapshot(self.target()), snapshot(new))
        self.assertTrue(self.state().is_file())

    def test_legacy_identical_can_be_adopted_or_removed(self):
        shutil.copytree(SOURCE / SKILLS[0], self.target())
        self.assert_ok(self.run_installer("--update", "--agent", "codex"))
        self.assertTrue(self.state().is_file())
        self.state().unlink()
        self.assert_ok(self.run_installer("--uninstall", "--agent", "codex"))
        self.assertFalse(self.target().exists())

    def test_legacy_uninstall_with_baseline(self):
        shutil.copytree(SOURCE / SKILLS[0], self.target())
        self.new_package()
        result = self.run_installer("--uninstall", "--agent", "codex")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertTrue(self.target().exists())
        self.assert_ok(self.run_installer("--uninstall", "--agent", "codex", "--baseline", str(ROOT)))
        self.assertFalse(self.target().exists())

    def test_invalid_state_preserves_skill(self):
        self.assert_ok(self.run_installer())
        self.state().write_text("corrupt", encoding="ascii")
        before = snapshot(self.target())
        result = self.run_installer("--uninstall")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertEqual(snapshot(self.target()), before)
        self.assertEqual(self.state().read_text(), "corrupt")

    def test_baseline_cannot_override_recorded_local_changes(self):
        self.assert_ok(self.run_installer())
        new = self.new_package()
        shutil.copyfile(new / "SKILL.md", self.target() / "SKILL.md")
        before = snapshot(self.target())
        result = self.run_installer("--uninstall", "--agent", "codex", "--baseline", str(self.package))
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertEqual(snapshot(self.target()), before)

    def test_update_installs_missing_and_uninstall_does_not_install(self):
        self.assert_ok(self.run_installer("--uninstall"))
        self.assertEqual(list(self.project.iterdir()), [])
        self.assert_ok(self.run_installer("--update"))
        self.assert_installed(self.project, ".agents")
        self.assert_installed(self.project, ".claude")

    def test_update_and_uninstall_mutually_exclusive(self):
        result = self.run_installer("--update", "--uninstall")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_interrupted_transaction_is_not_overwritten(self):
        self.assert_ok(self.run_installer())
        recovery = self.state().parent / ".transaction-interrupted"
        recovery.mkdir()
        (recovery / "backup.txt").write_text("preserve", encoding="utf-8")
        before = snapshot(self.project)
        result = self.run_installer("--uninstall")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(snapshot(self.project), before)

    def test_linked_skill_is_preserved(self):
        outside = self.root / "outside"
        shutil.copytree(SOURCE / SKILLS[0], outside)
        self.target().parent.mkdir(parents=True)
        try:
            self.target().symlink_to(outside, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("Directory symlinks unavailable")
        before = snapshot(outside)
        result = self.run_installer("--uninstall", "--agent", "codex")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertTrue(self.target().is_symlink())
        self.assertEqual(snapshot(outside), before)


if __name__ == "__main__":
    unittest.main()
