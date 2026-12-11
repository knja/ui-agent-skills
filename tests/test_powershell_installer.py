"""Run the same behavioral contract against each available PowerShell engine on Windows."""
import os
import shutil
import subprocess
import unittest
from pathlib import Path

import test_installer as contract

ROOT = Path(__file__).resolve().parents[1]
INSTALLER = ROOT / "install.ps1"


class PowerShellContract(contract.InstallerTests):
    """Base contract, instantiated only through concrete engine classes below."""
    engine = None

    def setUp(self):
        if os.name != "nt" or not self.engine or not shutil.which(self.engine):
            self.skipTest("Windows PowerShell engine not available")
        super().setUp()

    def run_installer(self, *args, user_scope=False):
        scope = [] if user_scope else ["-Scope", "project", "-Project", str(self.project)]
        names = {"--agent": "-Agent", "--dry-run": "-DryRun", "--update": "-Update", "--uninstall": "-Uninstall", "--baseline": "-Baseline"}
        return subprocess.run(
            [self.engine, "-NoLogo", "-NoProfile", "-NonInteractive",
             "-ExecutionPolicy", "Bypass", "-File", str(self.package / INSTALLER.name),
             *scope, *(names.get(arg, arg) for arg in args)],
            cwd=self.root, env=self.env, capture_output=True, text=True, errors="replace", timeout=90,
        )

    def test_project_path_with_spaces_and_unicode(self):
        self.project = self.root / "Project with spaces \u00e4"
        self.project.mkdir()
        self.assert_ok(self.run_installer())
        self.assert_installed(self.project, ".agents")
        self.assert_installed(self.project, ".claude")

    def test_existing_file_is_preserved(self):
        target = self.project / ".agents" / "skills" / contract.SKILLS[0]
        target.parent.mkdir(parents=True)
        target.write_text("local file", encoding="utf-8")
        result = self.run_installer("--agent", "codex")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertEqual(target.read_text(encoding="utf-8"), "local file")
        for skill in contract.SKILLS[1:]:
            self.assertTrue((target.parent / skill / "SKILL.md").is_file())

    def test_extra_empty_directory_is_a_conflict(self):
        self.assert_ok(self.run_installer())
        target = self.project / ".agents" / "skills" / contract.SKILLS[0] / "local-empty"
        target.mkdir()
        result = self.run_installer()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertTrue(target.is_dir())

    def test_hidden_file_is_preserved(self):
        self.assert_ok(self.run_installer())
        target = self.project / ".agents" / "skills" / contract.SKILLS[0] / "local.txt"
        target.write_text("custom hidden content", encoding="utf-8")
        subprocess.run(["attrib", "+h", str(target)], check=True)
        try:
            result = self.run_installer()
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertEqual(target.read_text(encoding="utf-8"), "custom hidden content")
        finally:
            subprocess.run(["attrib", "-h", str(target)], check=True)


    def test_binary_and_unicode_fingerprints_match_python(self):
        skill = self.new_package()
        (skill / "binary-\u00e4.dat").write_bytes(bytes(range(256)) + b"\r\n\x00")
        (skill / "empty-directory").mkdir()
        self.assert_ok(contract.InstallerTests.run_installer(self, "--agent", "codex"))
        self.assert_ok(self.run_installer("--agent", "claude"))
        self.assertEqual(self.state().read_bytes(), self.state(".claude").read_bytes())
        self.assertEqual(contract.snapshot(self.target()), contract.snapshot(self.target(".claude")))
        self.assert_ok(self.run_installer("--uninstall", "--agent", "codex"))
        self.assert_ok(contract.InstallerTests.run_installer(self, "--uninstall", "--agent", "claude"))
        self.assertFalse(self.target().exists())
        self.assertFalse(self.target(".claude").exists())

    def test_cross_installer_ownership(self):
        # Python installs, native PowerShell updates, Python uninstalls.
        self.assert_ok(contract.InstallerTests.run_installer(self))
        new = self.new_package()
        self.assert_ok(self.run_installer("--update"))
        self.assertEqual(contract.snapshot(self.target()), contract.snapshot(new))
        self.assert_ok(contract.InstallerTests.run_installer(self, "--uninstall"))
        self.assertFalse(self.target().exists())
        # Native PowerShell installs, Python recognizes the recorded digest.
        self.assert_ok(self.run_installer())
        self.assert_ok(contract.InstallerTests.run_installer(self, "--uninstall"))
        self.assertFalse(self.target().exists())


class WindowsPowerShellTests(PowerShellContract):
    engine = "powershell.exe"


class PowerShell7Tests(PowerShellContract):
    engine = "pwsh.exe"


def load_tests(loader, tests, pattern):
    """Avoid collecting the abstract contract as a third suite."""
    suite = unittest.TestSuite()
    for cls in (WindowsPowerShellTests, PowerShell7Tests):
        suite.addTests(loader.loadTestsFromTestCase(cls))
    return suite
