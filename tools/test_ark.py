"""Run with python3 tools/test_ark.py from an ARK checkout."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class ArkTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.vault = self.base / "my vault"
        self.script = Path(__file__).with_name("ark.py").resolve()

    def cli(self, *args, code=0):
        run = subprocess.run([sys.executable, "-B", self.script, *args], cwd=self.base,
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, code, run.stdout + run.stderr)
        self.assertEqual(run.stderr, "")
        return run.stdout

    def test_copy_each_starter_and_refuse_existing(self):
        for starter in ("team", "personal"):
            dest = self.base / starter
            self.cli("init", starter, dest)
            self.assertEqual(len(list(dest.rglob("*.md"))), 6)
            report = json.loads(self.cli("check", dest, "--json"))
            self.assertGreater(report["checked"], 0)
            self.assertEqual(report["issues"], [])
            (dest / "README.md").write_text("Keep this")
            self.cli("init", starter, dest, code=1)
            self.assertEqual((dest / "README.md").read_text(), "Keep this")
        self.vault.mkdir()
        self.cli("init", "team", self.vault, code=1)
        self.assertFalse(list(self.vault.iterdir()))

    def test_domain_first_starter_and_nested_links(self):
        self.cli("init", "personal-domains", self.vault)
        expected = {
            "README.md", "AGENTS.md", "health/README.md", "health/fitness/README.md",
            "finance/README.md", "travel/README.md", "goals/README.md",
            "projects/README.md", "people/README.md",
        }
        actual = {p.relative_to(self.vault).as_posix() for p in self.vault.rglob("*") if p.is_file()}
        self.assertEqual(expected, actual)
        domains = {p.split("/")[0] for p in actual if "/" in p and p.endswith(".md")}
        self.assertEqual(domains, {"health", "finance", "travel", "goals", "projects", "people"})
        for path in sorted(actual - {"AGENTS.md"}):
            report = json.loads(self.cli("check", self.vault, "--index", path, "--json"))
            self.assertEqual(report["issues"], [], path)
        manifest = self.base / "domain.json"
        manifest.write_text(json.dumps({"knowledge_base_refs": ["health/README.md"]}))
        report = json.loads(self.cli("check", self.vault, "--index", "health/README.md",
                                     "--cobra", manifest, "health/README.md", "--json"))
        self.assertEqual(report["cobra_reference"], "listed")
        before = {p.relative_to(self.vault): p.read_bytes() for p in self.vault.rglob("*") if p.is_file()}
        self.cli("init", "personal-domains", self.vault, code=1)
        self.assertEqual(before, {p.relative_to(self.vault): p.read_bytes() for p in self.vault.rglob("*") if p.is_file()})

    def test_domain_first_copy_uses_explicit_allowlist(self):
        source = self.base / "architectures" / "personal-domains"
        self.cli("init", "personal-domains", self.base / "domain-original")
        source.parent.mkdir()
        (self.base / "domain-original").rename(source)
        (self.base / "tools").mkdir()
        self.script = Path(shutil.copy(self.script, self.base / "tools"))
        (source / "health" / "fitness" / "unapproved.md").write_text("Fixture only")
        (source / "health" / "fitness" / "credentials.json").write_text("Fixture only")
        self.cli("init", "personal-domains", self.vault)
        self.assertFalse((self.vault / "health/fitness/unapproved.md").exists())
        self.assertFalse((self.vault / "health/fitness/credentials.json").exists())
        self.assertEqual(len(list(self.vault.rglob("*.md"))), 9)
        (source / "health" / "fitness" / "README.md").unlink()
        (source / "health" / "fitness" / "README.md").symlink_to(source / "AGENTS.md")
        self.cli("init", "personal-domains", self.base / "unsafe-domain", code=1)
        self.assertFalse((self.base / "unsafe-domain").exists())

    def test_clean_allowlist_and_symlinks(self):
        source = self.base / "architectures" / "personal"
        self.cli("init", "personal", self.base / "original")
        source.parent.mkdir()
        (self.base / "original").rename(source)
        (self.base / "tools").mkdir()
        self.script = Path(shutil.copy(self.script, self.base / "tools"))
        for name in (".env", ".git", "people/notes.md", "credentials.json"):
            (source / name).write_text("Sensitive")
        self.cli("init", "personal", self.vault)
        self.assertEqual(len([p for p in self.vault.rglob("*") if p.is_file()]), 6)
        (source / "AGENTS.md").unlink()
        (source / "AGENTS.md").symlink_to(source / ".env")
        self.cli("init", "personal", self.base / "unsafe", code=1)
        self.assertFalse((self.base / "unsafe").exists())

    def test_custom_layout_and_metadata_only(self):
        (self.vault / "map").mkdir(parents=True)
        (self.vault / "rules").write_text("Guide [outside](../../ignored)")
        (self.vault / "one file").write_bytes(b"\xff")
        (self.vault / "map" / "start").write_text(
            '[a](../one%20file#details) [b](<../one file> "caption")\n'
            '`[not a link](missing)`\n~~~\n[ignored](missing)\n~~~')
        result = self.cli("check", self.vault, "--index", "map/start", "--guide", "rules", "--json")
        self.assertEqual(json.loads(result), {"index": "ok", "guide": "ok", "checked": 2, "issues": []})

    def test_links_and_diagnostics_do_not_disclose_targets(self):
        self.vault.mkdir()
        (self.vault / "AGENTS.md").write_text("private data")
        (self.vault / "side").symlink_to(self.base, target_is_directory=True)
        links = ["missing-private", "side/private", "%2E%2E/private", "/private",
                 "https://private.invalid/", "file:///private", "#private"]
        body = "\n".join(f"[private]({s})" for s in links)
        (self.vault / "README.md").write_text(body + "\n[[private]]")
        result = self.cli("check", self.vault, "--json", code=1)
        self.assertNotIn("private", result)
        self.assertNotIn(str(self.base), result)
        issues = json.loads(result)["issues"]
        self.assertEqual([i["status"] for i in issues], [
            "missing", "unsafe", "unsafe", "unsafe", "unverified", "unsafe", "unverified", "unverified"])
        self.assertEqual(issues[0]["line"], 1)

    def test_cobra_declaration_in_shared_and_multiple_sources(self):
        self.cli("init", "team", self.vault)
        for domain, refs in [("events", ["shared-index"]), ("rooms", ["shared-index", "room-index"])]:
            manifest = self.base / (domain + ".json")
            data = json.dumps({"id": domain, "knowledge_base_refs": refs})
            manifest.write_text(data)
            result = self.cli("check", self.vault, "--cobra", manifest, "shared-index", "--json")
            self.assertEqual(json.loads(result)["cobra_reference"], "listed")
            self.assertNotIn("shared-index", result)
            result = self.cli("check", self.vault, "--cobra", manifest, "other", code=1)
            self.assertIn("not_listed", result)
            self.assertEqual(manifest.read_text(), data)

    def test_cobra_invalid_or_unreadable(self):
        self.cli("init", "personal", self.vault)
        manifest = self.base / "domain.json"
        args = ("check", self.vault, "--cobra", manifest, "sensitive", "--json")
        self.assertEqual(json.loads(self.cli(*args, code=1))["cobra_reference"], "missing")
        for contents in ["{", "{}", "null", "[]"] + [
                json.dumps({"knowledge_base_refs": value})
                for value in ([], "sensitive", [None], ["sensitive", "  "], [8])]:
            manifest.write_text(contents)
            result = self.cli(*args, code=1)
            self.assertEqual(json.loads(result)["cobra_reference"], "invalid")
            self.assertNotIn("sensitive", result)
        manifest.unlink()
        manifest.symlink_to(self.base / "sensitive")
        self.assertEqual(json.loads(self.cli(*args, code=1))["cobra_reference"], "unsafe")

    def test_invalid_entry_points(self):
        self.vault.mkdir()
        (self.vault / "README.md").write_text(" ")
        result = json.loads(self.cli("check", self.vault, "--json", code=1))
        self.assertEqual((result["index"], result["guide"]), ("empty", "missing"))
        (self.vault / "AGENTS.md").symlink_to(self.base / "sensitive")
        result = self.cli("check", self.vault, "--index", "../sensitive", code=1)
        self.assertEqual(result.count("unsafe"), 2)
        self.assertNotIn("sensitive", result)


if __name__ == "__main__":
    unittest.main()
