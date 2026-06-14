"""Smoke tests: validate that System2-OverlayTemplate composes cleanly against System2."""

import json
import os
import sys
import tempfile

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OVERLAY_ROOT = os.path.join(REPO_ROOT, "plugin")
SYSTEM2_ROOT = os.environ.get(
    "SYSTEM2_ROOT", os.path.join(os.path.dirname(REPO_ROOT), "System2")
)
SYSTEM2_PLUGIN = os.path.join(SYSTEM2_ROOT, "plugin")
COMPOSER_DIR = os.path.join(SYSTEM2_PLUGIN, "scripts")

sys.path.insert(0, COMPOSER_DIR)

from composer import compose, validate_manifest, _scan_for_injection  # noqa: E402

MANIFEST_PATH = os.path.join(OVERLAY_ROOT, "system2.overlay.json")
CONTRIBUTIONS_DIR = os.path.join(OVERLAY_ROOT, "contributions")

EXPECTED_CONTRIBUTION_IDS = {
    # Orchestrator
    "tmpl-principle-placeholder",
    "tmpl-gate1-consultation",
    # Delegation
    "tmpl-advisory-example",
    # executor
    "tmpl-executor-safety",
    "tmpl-executor-discipline",
    "tmpl-executor-verification",
    # code-reviewer
    "tmpl-reviewer-checklist",
    "tmpl-reviewer-surface-area",
    "tmpl-reviewer-simplification",
    # design-architect
    "tmpl-architect-constraints",
    "tmpl-architect-sections",
    # spec-coordinator
    "tmpl-spec-coordinator-context",
    "tmpl-spec-coordinator-style",
    # requirements-engineer
    "tmpl-requirements-guardrails",
    "tmpl-requirements-sections",
    # task-planner
    "tmpl-task-planner-rules",
    "tmpl-task-planner-fields",
    # test-engineer
    "tmpl-test-engineer-workflow",
    "tmpl-test-engineer-authoring",
    # security-sentinel
    "tmpl-security-threat-scope",
    # eval-engineer
    "tmpl-eval-guidance",
    # docs-release
    "tmpl-docs-writing",
    # repo-governor
    "tmpl-governor-discovery",
    # postmortem-scribe
    "tmpl-postmortem-guardrails",
    # mcp-toolsmith
    "tmpl-mcp-design-rules",
    # Spec artifact sections
    "tmpl-spec-domain-context",
    "tmpl-spec-domain-requirements",
    "tmpl-spec-domain-design",
    "tmpl-spec-domain-tasks",
}

EXPECTED_AGENTS = {
    "design-architect", "spec-coordinator", "requirements-engineer",
    "code-reviewer", "executor", "task-planner", "test-engineer",
    "security-sentinel", "docs-release", "eval-engineer",
    "repo-governor", "postmortem-scribe", "mcp-toolsmith",
}


def _load_schema_and_anchor_map():
    schema_path = os.path.join(SYSTEM2_PLUGIN, "schemas", "overlay.schema.json")
    anchor_path = os.path.join(SYSTEM2_PLUGIN, "schemas", "anchor-map.json")
    with open(schema_path) as f:
        schema = json.load(f)
    with open(anchor_path) as f:
        anchor_map = json.load(f)
    return schema, anchor_map


def _load_manifest():
    with open(MANIFEST_PATH) as f:
        return json.load(f)


def test_manifest_validates():
    manifest = _load_manifest()
    schema, anchor_map = _load_schema_and_anchor_map()
    result = validate_manifest(manifest, schema, OVERLAY_ROOT, anchor_map)
    assert result.valid, f"Validation errors: {result.errors}"
    assert result.errors == []


def test_no_validation_warnings():
    manifest = _load_manifest()
    schema, anchor_map = _load_schema_and_anchor_map()
    result = validate_manifest(manifest, schema, OVERLAY_ROOT, anchor_map)
    assert result.warnings == [], f"Validation warnings: {result.warnings}"


def test_content_files_exist_and_nonempty():
    manifest = _load_manifest()
    contributions = manifest["contributions"]

    for principle in contributions.get("orchestrator", {}).get("principles", []):
        path = os.path.join(OVERLAY_ROOT, principle["content_file"])
        assert os.path.isfile(path), f"Missing: {principle['content_file']}"
        assert os.path.getsize(path) > 0, f"Empty: {principle['content_file']}"

    for gate_num, gate_data in contributions.get("orchestrator", {}).get("gates", {}).items():
        for consultation in gate_data.get("consultation", []):
            path = os.path.join(OVERLAY_ROOT, consultation["content_file"])
            assert os.path.isfile(path), f"Missing: {consultation['content_file']}"
            assert os.path.getsize(path) > 0, f"Empty: {consultation['content_file']}"

    for agent_name, agent_data in contributions.get("agents", {}).items():
        for anchor, sections in agent_data.get("prompt_sections", {}).items():
            for section in sections:
                path = os.path.join(OVERLAY_ROOT, section["content_file"])
                assert os.path.isfile(path), f"Missing: {section['content_file']}"
                assert os.path.getsize(path) > 0, f"Empty: {section['content_file']}"


def test_auxiliary_agent_files_exist():
    manifest = _load_manifest()
    for agent in manifest["contributions"].get("auxiliary_agents", []):
        path = os.path.join(OVERLAY_ROOT, agent["agent_file"])
        assert os.path.isfile(path), f"Missing auxiliary agent: {agent['agent_file']}"
        assert os.path.getsize(path) > 0, f"Empty auxiliary agent: {agent['agent_file']}"


def test_hook_files_exist():
    """Hook scripts referenced in the manifest must exist."""
    manifest = _load_manifest()
    for agent_name, agent_data in manifest["contributions"].get("agents", {}).items():
        for hook in agent_data.get("hooks", []):
            path = os.path.join(OVERLAY_ROOT, hook["command"])
            assert os.path.isfile(path), f"Missing hook: {hook['command']}"
            assert os.path.getsize(path) > 0, f"Empty hook: {hook['command']}"


def test_no_injection_patterns_in_content():
    """Content files must not trigger the composer's injection scanner."""
    issues = []
    for root, _dirs, files in os.walk(CONTRIBUTIONS_DIR):
        for fname in sorted(files):
            if not fname.endswith(".md"):
                continue
            fpath = os.path.join(root, fname)
            with open(fpath) as f:
                content = f.read()
            warnings = _scan_for_injection(content, fpath)
            issues.extend(warnings)
    assert issues == [], f"Injection patterns found: {issues}"


def test_all_13_agents_covered():
    """Every pipeline agent has at least one prompt_sections contribution."""
    manifest = _load_manifest()
    covered = set(manifest["contributions"].get("agents", {}).keys())
    missing = EXPECTED_AGENTS - covered
    assert not missing, f"Agents without contributions: {missing}"


def test_full_anchor_coverage():
    """Every anchor point in the anchor map has a contribution."""
    manifest = _load_manifest()
    _, anchor_map = _load_schema_and_anchor_map()
    agents_contrib = manifest["contributions"].get("agents", {})

    missing = []
    for agent_name, agent_info in anchor_map["agents"].items():
        for anchor_name in agent_info.get("anchors", {}):
            sections = agents_contrib.get(agent_name, {}).get("prompt_sections", {})
            if anchor_name not in sections:
                missing.append(f"{agent_name}.{anchor_name}")
    assert not missing, f"Uncovered anchors: {missing}"


def test_all_spec_artifacts_covered():
    """All four spec artifacts have required_sections contributions."""
    manifest = _load_manifest()
    spec = manifest["contributions"].get("spec", {})
    for artifact in ["context", "requirements", "design", "tasks"]:
        sections = spec.get(artifact, {}).get("required_sections", [])
        assert len(sections) > 0, f"spec/{artifact}.md has no required sections"


def test_dry_run_compose_succeeds():
    with tempfile.TemporaryDirectory() as tmp:
        result = compose(
            base_path=SYSTEM2_PLUGIN,
            overlay_paths=[OVERLAY_ROOT],
            project_path=tmp,
            dry_run=True,
        )
        assert result["errors"] == [], f"Compose errors: {result['errors']}"
        assert result["claude_md"], "Composed CLAUDE.md is empty"


def test_composed_output_contains_overlay_markers():
    """Composed CLAUDE.md must contain key overlay content markers."""
    with tempfile.TemporaryDirectory() as tmp:
        result = compose(
            base_path=SYSTEM2_PLUGIN,
            overlay_paths=[OVERLAY_ROOT],
            project_path=tmp,
            dry_run=True,
        )
        claude_md = result["claude_md"]

        markers = [
            "overlay-template",
            "[Your domain]",
        ]
        for marker in markers:
            assert marker in claude_md, (
                f"Composed CLAUDE.md missing expected marker: {marker!r}"
            )


def test_all_contribution_ids_applied():
    with tempfile.TemporaryDirectory() as tmp:
        result = compose(
            base_path=SYSTEM2_PLUGIN,
            overlay_paths=[OVERLAY_ROOT],
            project_path=tmp,
            dry_run=True,
        )
        lock = result.get("lock", {})
        applied_ids = set()
        for id_list in lock.get("contributions_applied", {}).values():
            applied_ids.update(id_list)

        missing = EXPECTED_CONTRIBUTION_IDS - applied_ids
        assert not missing, f"Contributions not applied: {missing}"


def test_contribution_id_prefix():
    """All contribution IDs use the tmpl- prefix."""
    manifest = _load_manifest()
    bad_ids = []

    def collect_ids(obj):
        if isinstance(obj, dict):
            if "id" in obj and isinstance(obj["id"], str):
                if not obj["id"].startswith("tmpl-"):
                    bad_ids.append(obj["id"])
            for v in obj.values():
                collect_ids(v)
        elif isinstance(obj, list):
            for item in obj:
                collect_ids(item)

    collect_ids(manifest["contributions"])
    assert not bad_ids, f"IDs without tmpl- prefix: {bad_ids}"


def test_summaries_present_for_non_inline():
    """Every non-inline prompt_section contribution has a summary."""
    manifest = _load_manifest()
    missing = []
    for agent_name, agent_data in manifest["contributions"].get("agents", {}).items():
        for anchor, sections in agent_data.get("prompt_sections", {}).items():
            for section in sections:
                if not section.get("inline", False) and "summary" not in section:
                    missing.append(f"{agent_name}.{anchor}.{section.get('id', '?')}")
    assert not missing, f"Missing summaries: {missing}"


def test_all_contribution_types_present():
    """Template demonstrates every contribution type in the schema."""
    manifest = _load_manifest()
    contributions = manifest["contributions"]

    assert "orchestrator" in contributions, "Missing orchestrator contributions"
    assert "principles" in contributions["orchestrator"], "Missing orchestrator.principles"
    assert "gates" in contributions["orchestrator"], "Missing orchestrator.gates"
    assert "delegation" in contributions, "Missing delegation contributions"
    assert "advisory_sources" in contributions["delegation"], "Missing delegation.advisory_sources"
    assert "agents" in contributions, "Missing agents contributions"
    assert "spec" in contributions, "Missing spec contributions"
    assert "auxiliary_agents" in contributions, "Missing auxiliary_agents"
    assert "mcp_servers" in contributions, "Missing mcp_servers"
    assert "permissions" in contributions, "Missing permissions"

    executor = contributions["agents"].get("executor", {})
    assert "tools" in executor, "Missing agents.executor.tools"
    assert "hooks" in executor, "Missing agents.executor.hooks"


ALL_TESTS = [
    test_manifest_validates,
    test_no_validation_warnings,
    test_content_files_exist_and_nonempty,
    test_auxiliary_agent_files_exist,
    test_hook_files_exist,
    test_no_injection_patterns_in_content,
    test_all_13_agents_covered,
    test_full_anchor_coverage,
    test_all_spec_artifacts_covered,
    test_dry_run_compose_succeeds,
    test_composed_output_contains_overlay_markers,
    test_all_contribution_ids_applied,
    test_contribution_id_prefix,
    test_summaries_present_for_non_inline,
    test_all_contribution_types_present,
]


if __name__ == "__main__":
    passed = 0
    failed = 0
    for test_fn in ALL_TESTS:
        try:
            test_fn()
            print(f"  [PASS] {test_fn.__name__}")
            passed += 1
        except AssertionError as e:
            print(f"  [FAIL] {test_fn.__name__}: {e}")
            failed += 1
        except Exception as e:
            print(f"  [ERROR] {test_fn.__name__}: {e}")
            failed += 1
    print(f"\n{passed} passed, {failed} failed, {passed + failed} total")
    sys.exit(0 if failed == 0 else 1)
