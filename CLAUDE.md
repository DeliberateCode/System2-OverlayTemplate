# System2-OverlayTemplate Development

This repo is a System2 overlay template — it does not run System2's agent pipeline itself.
It provides placeholder contribution content that System2's compose engine injects into
pipeline agents. Clone this repo and replace the placeholder content to build your own overlay.

## Project Structure

```
plugin/                              # Installable unit (referenced by marketplace.json)
├── .claude-plugin/plugin.json       # Plugin identity
├── system2.overlay.json             # Overlay manifest (contribution declarations)
├── contributions/                   # Content files referenced by the manifest
│   ├── orchestrator/                # Principles and gate consultations
│   │   ├── principle.md             # Operating principle injected into CLAUDE.md
│   │   └── gate1-consultation.md    # Gate 1 pre-delegation check
│   └── agents/                      # Prompt sections injected into pipeline agents
│       ├── executor-safety.md       # (inline: true — content inlined in CLAUDE.md)
│       ├── executor-discipline.md   # (inline: false — referenced as file pointer)
│       └── ...                      # One file per anchor point (22 total)
├── agents/                          # Auxiliary agent definitions
│   └── template-scout.md            # Non-pipeline agent with YAML frontmatter
└── hooks/                           # Hook scripts referenced by the manifest
    └── post-edit-check.py           # Example PostToolUse hook (stdlib only)
scripts/sync_version.py              # Propagates VERSION into the three manifests
tests/                               # Smoke tests (compose against local System2)
VERSION                              # Single source of truth for the overlay version
Makefile                             # sync-version, test, clean targets
```

## Testing

Smoke tests validate the manifest, content files, and dry-run composition against System2.
System2 must be cloned alongside this repo at `../System2`.

```bash
python3 tests/test_compose_smoke.py
```

Or with pytest:

```bash
pytest tests/
```

## Versioning

`VERSION` at the repo root is the single source of truth. The three manifests
(`.claude-plugin/marketplace.json`, `plugin/.claude-plugin/plugin.json`,
`plugin/system2.overlay.json`) are kept in sync from it — never edit their `version`
fields by hand. After editing `VERSION`, run `make sync-version` and commit the result.
CI (`.github/workflows/version-check.yml`) runs `python3 scripts/sync_version.py --check`
and fails if any manifest drifts. See CONTRIBUTING.md.

## Conventions

- Contribution content files are plain Markdown — no frontmatter, no YAML.
- Each file is self-contained guidance for a specific anchor point in a specific agent.
- Content should be prescriptive but scoped: tell the agent what to do, not how System2 works.
- Summaries in `system2.overlay.json` must accurately reflect the content file — the orchestrator
  reads the summary to decide whether to include the full content in a delegation.
- Contribution IDs use the `tmpl-` prefix (for "template"). Replace with your own prefix.
- All IDs must be unique across the manifest.

## Overlay Manifest Schema

The manifest (`plugin/system2.overlay.json`) is validated against System2's
`plugin/schemas/overlay.schema.json`. Valid contribution types: orchestrator principles,
gate consultations, agent prompt sections (keyed by anchor name), spec required sections,
delegation advisory sources, auxiliary agents, MCP servers, and permissions.

Valid anchor names per agent are defined in `plugin/schemas/anchor-map.json` in System2.

## Adding Contributions

1. Write the content file in `plugin/contributions/`.
2. Add the contribution declaration to `plugin/system2.overlay.json` with a unique prefixed ID.
3. Add the ID to `EXPECTED_CONTRIBUTION_IDS` in `tests/test_compose_smoke.py`.
4. Run smoke tests to validate.

## Inline vs. File-Pointer Contributions

Agent prompt sections support two modes via the `inline` field:

- **`inline: true`** — Content is inserted directly into the composed CLAUDE.md. Best for
  short, critical directives (safety rules, hard constraints). No `summary` field needed.
- **`inline: false`** (default) — Content is copied to `.system2/overlays/<name>/` and
  referenced as a file pointer. The `summary` field is required and must accurately describe
  the content, since the orchestrator reads the summary to decide relevance. Best for longer,
  domain-specific guidance.

This template uses `inline: true` for executor safety rules and `inline: false` for
everything else, demonstrating both patterns.
