"""Exercise the installed-channel compiler contracts, not private composer imports."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
SYSTEM2 = Path(os.environ.get("SYSTEM2_ROOT", ROOT.parent / "System2")).resolve()
STARTER = ROOT / "plugin"
REFERENCE = ROOT / "examples/schema-reference"
TARGETS = ("claude-code", "pi", "codex", "antigravity")
# Project-relative artifacts written by the workspace commands (not package builds).
WORKFLOWS = {
    "claude-code": ".system2/claude-code/orchestrator.md",
    "pi": ".system2/pi/.pi/prompts/system2.md",
    "codex": ".system2/codex/skills/system2/SKILL.md",
    "antigravity": ".system2/antigravity/skills/system2/SKILL.md",
}
ROLE_PATHS = {
    "pi": ".system2/pi/.pi/skills/system2-role-{role}/SKILL.md",
    "codex": ".system2/codex/skills/system2-role-{role}/SKILL.md",
    "antigravity": ".system2/antigravity/agents/{role}.md",
}


def manifest(source):
    return json.loads((source / "system2.overlay.json").read_text())


def contribution_ids(node):
    if isinstance(node, dict):
        if "id" in node:
            yield node["id"]
        for value in node.values():
            yield from contribution_ids(value)
    elif isinstance(node, list):
        for item in node:
            yield from contribution_ids(item)


def snapshot(root):
    return {p.relative_to(root): p.read_bytes() if p.is_file() else None for p in root.rglob("*")}


class CompositionTest(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory(prefix="overlay test ")
        self.addCleanup(scratch.cleanup)
        root = Path(scratch.name).resolve()
        self.project = root / "project"
        self.project.mkdir()
        self.home = root / "home"
        self.home.mkdir()

    def cli(self, target, verb, *args):
        if target == "claude-code":
            base = SYSTEM2 / "plugin"
            cmd = [sys.executable, "-ISB", base / "scripts/composer.py", "--base", base,
                   "--project", self.project]
            cmd += {"compile": [], "doctor": ["--doctor"], "from-lock": ["--from-lock"],
                    "uninstall": ["--uninstall"]}[verb]
        else:
            cmd = [sys.executable, "-ISB", SYSTEM2 / "distributions" / target / "compiler/run.py", verb]
            if verb == "uninstall":
                cmd.append("--name")
        result = subprocess.run([*cmd, *args, "--format", "json"], cwd=self.project,
                                env={**os.environ, "HOME": str(self.home), "SYSTEM2_USE_BUNDLE": "1"},
                                capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return json.loads(result.stdout), result.stderr

    def test_reference_inventory(self):
        ref = manifest(REFERENCE)["contributions"]
        anchors = json.loads((SYSTEM2 / "plugin/schemas/anchor-map.json").read_text())["agents"]
        self.assertEqual(set(ref["agents"]), set(anchors))
        for role, info in anchors.items():
            sections = ref["agents"][role]["prompt_sections"]
            self.assertEqual({key for key, entries in sections.items() if entries}, set(info["anchors"]))
        self.assertEqual({key for key, v in ref["spec"].items() if v["required_sections"]},
                         {"context", "requirements", "design", "tasks"})
        self.assertTrue(ref["orchestrator"]["principles"] and ref["orchestrator"]["gates"])
        self.assertTrue(ref["delegation"]["advisory_sources"] and ref["auxiliary_agents"])

    def test_identity_and_ids(self):
        marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())["plugins"][0]
        plugin = json.loads((STARTER / ".claude-plugin/plugin.json").read_text())
        self.assertEqual((ROOT / marketplace["source"]).resolve(), STARTER)
        self.assertEqual(marketplace["name"], plugin["name"])
        self.assertEqual(plugin["name"], manifest(STARTER)["name"])
        seen = set()
        for source, prefix in ((STARTER, "rollback-"), (REFERENCE, "tmpl-")):
            for cid in contribution_ids(manifest(source)["contributions"]):
                self.assertTrue(cid.startswith(prefix), cid)
                self.assertNotIn(cid, seen)
                seen.add(cid)

    def check_guidance(self, target, source):
        overlay = manifest(source)
        c = overlay["contributions"]
        workflow = (self.project / WORKFLOWS[target]).read_text()
        orchestrator = c.get("orchestrator", {})
        for p in orchestrator.get("principles", []):
            body = (source / p["content_file"]).read_text().strip()
            self.assertTrue(body, p["content_file"])
            self.assertIn(body, workflow)
        for num, gate in orchestrator.get("gates", {}).items():
            gate_text = workflow.split(f"- Gate {num} (", 1)[1].split("- Gate ", 1)[0]
            for entry in gate["consultation"]:
                # Pi, Codex, and Antigravity indent continuation lines in the gate checklist.
                body = (source / entry["content_file"]).read_text().strip()
                self.assertTrue(body, entry["content_file"])
                for line in body.splitlines():
                    self.assertIn(line, gate_text)
                self.assertIn(entry["phase"], gate_text)
        for artifact in c.get("spec", {}).values():
            for section in artifact["required_sections"]:
                self.assertIn(section["section_heading"], workflow)
        for advisory in c.get("delegation", {}).get("advisory_sources", []):
            self.assertIn(advisory["description"], workflow)
        for role, data in c.get("agents", {}).items():
            for entries in data.get("prompt_sections", {}).values():
                for entry in entries:
                    relative = entry["content_file"]
                    body = (source / relative).read_text().strip()
                    self.assertTrue(body, relative)
                    if target != "claude-code":
                        role_file = Path(ROLE_PATHS[target].format(role=role))
                        self.assertIn(role_file.as_posix(), workflow)
                        self.assertIn(body, (self.project / role_file).read_text())
                    elif entry.get("inline", False):
                        self.assertIn(body, workflow)
                    else:
                        pointer = Path(".system2/overlays", overlay["name"], relative)
                        self.assertIn(pointer.as_posix(), workflow)
                        self.assertIn(entry["summary"], workflow)
                        self.assertEqual(body, (self.project / pointer).read_text().strip())
        for aux in c.get("auxiliary_agents", []):
            definition = (source / aux["agent_file"]).read_text()
            if target == "claude-code":
                dest = Path(".claude/agents", aux["name"] + ".md")
            else:
                dest = Path(ROLE_PATHS[target].format(role=aux["name"]))
            rendered = (self.project / dest).read_text()
            self.assertIn(definition.split("---", 2)[2].strip(), rendered)
            if target == "claude-code":
                for line in definition.split("---", 2)[1].splitlines():
                    if line.startswith(("name:", "tools:")):
                        self.assertIn(line, rendered.splitlines())
            elif target == "antigravity":
                self.assertIn("subagent: true", rendered.splitlines())
                self.assertIn("mainAgent: false", rendered.splitlines())
            else:
                self.assertNotIn("\ntools:", rendered)
            self.assertIn(dest.as_posix(), workflow)
        if source == REFERENCE:
            for suggestion in (c["mcp_servers"][0]["name"], c["permissions"][0]["tool"]):
                self.assertEqual(suggestion in workflow, target == "claude-code", suggestion)

    def exercise(self, source):
        caller_files = {"CLAUDE.md": "Caller-owned instructions.\n",
                        "AGENTS.md": "Caller-owned instructions.\n", ".mcp.json": "{}\n",
                        ".claude/settings.json": "{}\n", ".pi/settings.json": "{}\n",
                        ".codex/config.toml": "# Caller-owned settings\n"}
        for path, text in caller_files.items():
            dest = self.project / path
            dest.parent.mkdir(exist_ok=True)
            dest.write_text(text)
        c = manifest(source)["contributions"]
        required_ids = set(contribution_ids(c)) | {a["name"] for a in c.get("auxiliary_agents", [])}
        # Failed applies must not cascade into misleading missing-lock failures.
        applied = []
        for target in TARGETS:
            with self.subTest(target=target, overlay=source.name):
                before = snapshot(self.project)
                expected = {}
                if source == REFERENCE:
                    expected = {"agents.executor.tools": 1, "agents.executor.hooks": 1}
                    if target != "claude-code":
                        expected.update(mcp_servers=1, permissions=1)
                for preview in (True, False):
                    args = ["--dry-run"] if preview else []
                    result, stderr = self.cli(target, "compile", "--overlays", source, *args)
                    report = result["report"]
                    self.assertEqual(report["deferred"], expected)
                    warnings = []
                    if expected and target != "claude-code":
                        warning = f"{target} does not apply these overlay contributions: " + ", ".join(sorted(expected))
                        warnings.append(warning)
                        self.assertIn(warning, stderr)
                    self.assertEqual(report["validation_warnings"], warnings)
                    self.assertFalse(report["injection_warnings"], report["injection_warnings"])
                    scopes = report["contributions_applied"]
                    self.assertFalse(set(expected) & set(scopes))
                    applied_ids = {cid for entries in scopes.values() for cid in entries}
                    suggestions = set()
                    if target == "claude-code":
                        suggestions.update(s["name"] for s in c.get("mcp_servers", []))
                        suggestions.update(p["tool"] for p in c.get("permissions", []))
                    self.assertEqual(applied_ids, required_ids | suggestions)
                    if preview:
                        self.assertEqual(before, snapshot(self.project))
                self.check_guidance(target, source)
                status, _ = self.cli(target, "doctor")
                self.assertEqual(status["status"], "current" if target == "claude-code" else "ok")
                self.cli(target, "from-lock")
                self.check_guidance(target, source)
                for path, text in caller_files.items():
                    self.assertEqual((self.project / path).read_text(), text, path)
                applied.append(target)

        # Applying a later channel must leave earlier workflows usable too.
        for target in applied:
            self.check_guidance(target, source)
        name = manifest(source)["name"]
        for target in applied:
            before = snapshot(self.project)
            self.cli(target, "uninstall", name, "--dry-run")
            self.assertEqual(before, snapshot(self.project))
            self.cli(target, "uninstall", name)
            if target == "claude-code":
                for peer in ROLE_PATHS:
                    channel = Path(".system2", peer)
                    self.assertEqual({p.relative_to(channel): v for p, v in before.items() if channel in p.parents},
                                     snapshot(self.project / channel))
            else:
                channel = Path(".system2", target)
                outside = {p: v for p, v in before.items() if not p.is_relative_to(channel)}
                after = snapshot(self.project)
                self.assertEqual(outside, {p: v for p, v in after.items() if not p.is_relative_to(channel)})
                self.assertFalse(any(p.is_file() for p in (self.project / channel).rglob("*")))
        for path, text in caller_files.items():
            self.assertEqual((self.project / path).read_text(), text, path)
        self.assertEqual({str(p) for p, v in snapshot(self.project).items() if v is not None},
                         set(caller_files))

    def test_portable_starter(self):
        c = manifest(STARTER)["contributions"]
        self.assertEqual(c["orchestrator"]["gates"]["4"]["consultation"][0]["phase"], "post-completion")
        self.assertEqual(c["spec"]["tasks"]["required_sections"][0]["section_heading"], "Rollback evidence")
        for role, anchor in (("executor", "verification_rules"), ("code-reviewer", "review_criteria")):
            entry = c["agents"][role]["prompt_sections"][anchor][0]
            self.assertIn("rollback", (STARTER / entry["content_file"]).read_text().lower())
        self.exercise(STARTER)

    def test_refresh_reads_changed_source(self):
        source = self.home.parent / "overlay source"
        shutil.copytree(STARTER, source)
        relative = "contributions/agents/executor-verification.md"
        cached = Path(".system2/overlays", manifest(source)["name"], relative)
        for target in TARGETS:
            self.cli(target, "compile", "--overlays", source)
        with (source / relative).open("a") as f:
            f.write("\nRecord the recovery fixture revision.\n")
        for target in TARGETS:
            with self.subTest(target=target):
                before = snapshot(self.project)
                self.cli(target, "from-lock", "--dry-run")
                self.assertEqual(before, snapshot(self.project))
                self.cli(target, "from-lock")
                dest = cached if target == "claude-code" else Path(ROLE_PATHS[target].format(role="executor"))
                self.assertIn("Record the recovery fixture revision.", (self.project / dest).read_text())

    def test_schema_reference(self):
        self.exercise(REFERENCE)


if __name__ == "__main__":
    unittest.main()
