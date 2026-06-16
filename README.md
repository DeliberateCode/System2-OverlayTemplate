# System2-OverlayTemplate

A canonical template for building [System2](https://github.com/DeliberateCode/System2) overlays. Clone this repo, replace the placeholder content with your domain-specific guidance, and you have a working overlay.

## What is a System2 Overlay?

An overlay is a composable extension that adds domain-specific guidance to System2's 13-agent pipeline. Overlays are **additive only** — they inject new principles, constraints, and review criteria without removing any existing capability.

When composed, an overlay's contributions are injected into the orchestrator's `CLAUDE.md` at declared insertion points (anchors) — either inlined directly or referenced as file pointers in delegation instructions. The result is a System2 installation that's specialized for your domain.

> **This is a template, not a production overlay.** The content files contain placeholder text. Do not compose this overlay into a real project without first replacing the placeholder content with your domain-specific guidance.

## What This Template Demonstrates

This template includes working examples of every contribution type in the overlay schema.

| Contribution Type | Count | What It Does |
|---|---|---|
| Orchestrator principles | 1 | Operating philosophy composed into CLAUDE.md |
| Gate consultations | 1 | Domain-specific check at Gate 1 (pre-delegation) |
| Delegation advisory sources | 1 | External data source the orchestrator can consult |
| Agent prompt sections | 22 | Guidance composed into CLAUDE.md at anchor points across all 13 agents |
| Spec required sections | 4 | Domain-specific sections required in spec artifacts |
| Auxiliary agents | 1 | Non-pipeline agent for domain-specific queries |
| MCP servers | 1 | Tool server configuration suggestion |
| Agent tools | 1 | Tool added to an agent's tool list |
| Agent hooks | 1 | PostToolUse hook script for edit validation |
| Permissions | 1 | Tool permission suggestion |

**Coverage: 22/22 anchor points across all 13 pipeline agents.**

## Prerequisites

This is an **overlay** — it patches an existing [System2](https://github.com/DeliberateCode/System2) installation. System2 must be installed first.

### Install System2 (if not already installed)

```
/plugin marketplace add DeliberateCode/System2
/plugin install system2@system2-marketplace
```

Restart Claude Code, then initialize in your target project:

```
/system2:init
```

Restart Claude Code again so the orchestrator instructions take effect.

---

## Quick Start: Build Your Own Overlay

### 1. Clone the template

```bash
git clone https://github.com/DeliberateCode/System2-OverlayTemplate.git System2-MyOverlay
cd System2-MyOverlay
```

### 2. Choose your ID prefix

Every contribution ID must be unique across all overlays that compose together. Pick a short prefix (e.g., `my-` or `sec-` or `perf-`) and use it for all IDs.

### 3. Update identity files

Edit these files with your overlay's name, description, and author:

- `.claude-plugin/marketplace.json` — marketplace discovery
- `plugin/.claude-plugin/plugin.json` — plugin manifest
- `plugin/system2.overlay.json` — the `name`, `description`, and `tags` fields

The version is managed separately: `VERSION` at the repo root is the single source of truth. Edit it, then run `make sync-version` to propagate it into all three manifests. Never hand-edit the `version` fields. See [CONTRIBUTING.md](CONTRIBUTING.md#versioning).

### 4. Replace contribution content

Each file in `plugin/contributions/` contains placeholder text with `[bracketed instructions]` explaining what to replace. Work through them:

- **`contributions/orchestrator/principle.md`** — Your overlay's core operating philosophy.
- **`contributions/orchestrator/gate1-consultation.md`** — Domain-specific gate check (or delete the gate contribution from the manifest if you don't need one).
- **`contributions/agents/*.md`** — One file per anchor point. Each file tells a specific agent what to do differently in your domain.

### 5. Update summaries

For every `inline: false` contribution in `system2.overlay.json`, the `summary` field must accurately describe the content file. The orchestrator reads summaries to decide relevance — inaccurate summaries cause content to be skipped or misapplied.

### 6. Remove contribution types you don't need

Not every overlay needs every contribution type. If your overlay doesn't need:
- **Gate consultations** — remove the `gates` object from `orchestrator`
- **Delegation advisory sources** — remove the `delegation` object
- **Auxiliary agents** — remove `auxiliary_agents` and delete `plugin/agents/`
- **MCP servers** — remove `mcp_servers`
- **Permissions** — remove `permissions`
- **Spec sections** — remove individual artifacts from `spec`
- **Specific agent anchors** — remove individual anchor entries (but consider covering all 13 agents for comprehensive guidance)

### 7. Update smoke tests

In `tests/test_compose_smoke.py`:
- Update `EXPECTED_CONTRIBUTION_IDS` to match your manifest
- Update `test_composed_output_contains_overlay_markers` with markers from your content
- If you removed agents from coverage, update or remove `test_all_13_agents_covered` and `test_full_anchor_coverage`

### 8. Run smoke tests

```bash
python3 tests/test_compose_smoke.py
```

All tests should pass. System2 must be cloned alongside your overlay at `../System2`.

### 9. Test composition

Navigate to a System2-enabled project and compose. The path must point to the **`plugin/` directory** (where `system2.overlay.json` lives), not the repo root:

```
/system2:compose --dry-run /path/to/System2-MyOverlay/plugin
```

Review the composed output, then apply:

```
/system2:compose /path/to/System2-MyOverlay/plugin
```

---

## Overlay Structure

```
System2-OverlayTemplate/
├── .claude-plugin/
│   └── marketplace.json                # Marketplace discovery
├── plugin/                             # Installable unit (source: "./plugin" in marketplace)
│   ├── .claude-plugin/
│   │   └── plugin.json                 # Plugin manifest
│   ├── system2.overlay.json            # Overlay manifest (contribution declarations)
│   ├── contributions/                  # Content files (read by compose engine)
│   │   ├── orchestrator/
│   │   │   ├── principle.md            # Operating principle
│   │   │   └── gate1-consultation.md   # Gate 1 pre-delegation check
│   │   └── agents/                     # Prompt sections for all 13 pipeline agents
│   │       ├── executor-safety.md      # (inline: true example)
│   │       ├── executor-discipline.md
│   │       ├── executor-verification.md
│   │       ├── reviewer-checklist.md
│   │       ├── reviewer-surface-area.md
│   │       ├── reviewer-simplification.md
│   │       ├── architect-constraints.md
│   │       ├── architect-sections.md
│   │       ├── spec-coordinator-context.md
│   │       ├── spec-coordinator-style.md
│   │       ├── requirements-guardrails.md
│   │       ├── requirements-sections.md
│   │       ├── task-planner-rules.md
│   │       ├── task-planner-fields.md
│   │       ├── test-engineer-workflow.md
│   │       ├── test-engineer-authoring.md
│   │       ├── security-threat-scope.md
│   │       ├── eval-guidance.md
│   │       ├── docs-writing.md
│   │       ├── governor-discovery.md
│   │       ├── postmortem-guardrails.md
│   │       └── mcp-design-rules.md
│   ├── agents/
│   │   └── template-scout.md           # Auxiliary agent definition
│   └── hooks/
│       └── post-edit-check.py          # Example PostToolUse hook script
├── tests/
│   └── test_compose_smoke.py           # Composition smoke tests
├── scripts/
│   └── sync_version.py                 # Propagates VERSION into the three manifests
├── .github/workflows/
│   └── version-check.yml               # CI: fails if manifests drift from VERSION
├── VERSION                             # Single source of truth for the overlay version
├── Makefile                            # `make sync-version`, `make test`, `make clean`
├── CLAUDE.md                           # Development instructions
├── CONTRIBUTING.md                     # Versioning and testing workflow
├── CHANGELOG.md
├── README.md
└── LICENSE
```

## How Composition Works

1. **`/plugin marketplace add`** clones the repo and reads `.claude-plugin/marketplace.json`.
2. **`/plugin install`** copies `./plugin` (including `system2.overlay.json` and `contributions/`) to the plugin cache.
3. **`/system2:compose <path>`** reads the overlay manifest, validates contributions against System2's schema and anchor map, and generates composed artifacts:
   - `CLAUDE.md` with overlay-contributed sections composed at declared anchor points
   - `.system2/overlays/<name>/` with local copies of overlay content
   - `.claude/agents/<auxiliary-agent>.md` with auxiliary agent definitions
   - `spec/overlay-manifest.lock` with composition state for drift detection
4. **`/system2:compose --from-lock`** recomposes using paths from the lock file (idempotent).
5. **`/system2:doctor`** checks whether the composition is current, stale, or broken.
6. **`/system2:compose --uninstall <name>`** cleanly removes an overlay.

## Contribution Types Reference

### Orchestrator Principles

Operating principles appended to the orchestrator's CLAUDE.md. These shape how the orchestrator evaluates every delegation and decision.

```json
"principles": [{
  "id": "my-principle-name",
  "content_file": "contributions/orchestrator/principle.md",
  "after": null
}]
```

### Gate Consultations

Domain-specific checks injected at pipeline quality gates (1-5). Phases: `pre-delegation` (before the gate's agent runs) or `post-completion` (after the agent finishes).

```json
"gates": {
  "1": {
    "consultation": [{
      "id": "my-gate1-check",
      "content_file": "contributions/orchestrator/gate1.md",
      "phase": "pre-delegation"
    }]
  }
}
```

### Agent Prompt Sections

Guidance composed into `CLAUDE.md` at agent-specific anchor points. Content is either inlined or referenced as file pointers in delegation instructions. Each agent has named anchors (see `anchor-map.json` in System2).

```json
"agents": {
  "executor": {
    "prompt_sections": {
      "safety_rules": [{
        "id": "my-executor-safety",
        "content_file": "contributions/agents/executor-safety.md",
        "inline": true
      }]
    }
  }
}
```

- **`inline: true`** — Content inserted directly into CLAUDE.md. Best for short, critical directives.
- **`inline: false`** (default) — Content referenced as a file pointer. Requires a `summary` field.

### Agent Tools

Additional tools added to an agent's tool list.

```json
"agents": {
  "executor": {
    "tools": [{
      "tool_name": "WebSearch",
      "justification": "Why this agent needs this tool"
    }]
  }
}
```

### Agent Hooks

Event-triggered scripts that run before or after tool calls, or when a subagent stops. Hook scripts must use Python 3.8+ stdlib only.

```json
"agents": {
  "executor": {
    "hooks": [{
      "event": "PostToolUse",
      "matcher": "Edit|Write",
      "command": "hooks/post-edit-check.py"
    }]
  }
}
```

- **`event`** — `PreToolUse`, `PostToolUse`, or `SubagentStop`
- **`matcher`** — Regex matching tool names (required for `PreToolUse` and `PostToolUse`)
- **`command`** — Path to the hook script, relative to the overlay directory

### Spec Required Sections

Sections that must appear in spec artifacts (`context`, `requirements`, `design`, `tasks`).

```json
"spec": {
  "context": {
    "required_sections": [{
      "id": "my-context-section",
      "section_heading": "My Domain Context",
      "description": "What this section should contain"
    }]
  }
}
```

### Delegation Advisory Sources

External data sources the orchestrator can consult when delegating work. Resolution types: `orchestrator-relay`, `bash-cli`, `mcp`.

```json
"delegation": {
  "advisory_sources": [{
    "id": "my-advisory",
    "name": "My data source",
    "description": "What this source provides",
    "resolution": "bash-cli"
  }]
}
```

### Auxiliary Agents

Non-pipeline agents for domain-specific queries. Must have `pipeline: false`.

```json
"auxiliary_agents": [{
  "name": "my-scout",
  "role": "Query delegation target for domain operations",
  "pipeline": false,
  "delegation_policy": "orchestrator_optional",
  "agent_file": "agents/my-scout.md"
}]
```

### MCP Servers and Permissions

Suggestions for MCP server configuration and tool permissions. These are validated at composition time but registered separately.

```json
"mcp_servers": [{
  "name": "my-server",
  "description": "What this server provides",
  "config": { "type": "stdio", "command": "my-tool", "args": ["serve"] },
  "required_by": ["my-advisory"]
}],
"permissions": [{
  "tool": "Bash(my-tool*)",
  "reason": "Why this permission is needed",
  "required_by": ["my-advisory"]
}]
```

## Compatibility

Declare overlay compatibility in the manifest:

```json
"compatibility": {
  "known_conflicts": ["conflicting-overlay-name"],
  "tested_with": ["known-compatible-overlay"],
  "review_when_combined_with_tags": ["architecture-policy"]
}
```

- **`known_conflicts`** — Blocks composition (exit code 2)
- **`tested_with`** — Informational
- **`review_when_combined_with_tags`** — Triggers semantic tension warnings if another overlay shares these tags

## Anchor Map

Valid anchors per agent (from System2's `anchor-map.json`):

| Agent | Anchors |
|---|---|
| executor | `safety_rules`, `implementation_discipline`, `verification_rules` |
| code-reviewer | `review_criteria`, `surface_area_delta`, `simplification_criteria` |
| design-architect | `design_constraints`, `required_output_sections` |
| spec-coordinator | `required_context_sections`, `style_requirements` |
| requirements-engineer | `guardrails`, `required_req_sections` |
| task-planner | `planning_rules`, `task_fields` |
| test-engineer | `verification_workflow`, `test_authoring_rules` |
| security-sentinel | `threat_model_scope` |
| eval-engineer | `eval_guidance` |
| docs-release | `writing_rules` |
| repo-governor | `discovery_process` |
| postmortem-scribe | `postmortem_guardrails` |
| mcp-toolsmith | `design_rules` |

## Authoritative Source

This template demonstrates the overlay contract but is not itself the specification. The authoritative sources are:

- **Schema**: `plugin/schemas/overlay.schema.json` in [System2](https://github.com/DeliberateCode/System2)
- **Anchor map**: `plugin/schemas/anchor-map.json` in System2
- **Composer**: `plugin/scripts/composer.py` in System2
- **Compose skill**: `plugin/skills/compose/SKILL.md` in System2

When this template and the schema disagree, the schema wins.

## License

MIT
