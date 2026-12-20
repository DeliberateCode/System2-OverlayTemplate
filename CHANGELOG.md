# Changelog

## 0.2.0 — Unreleased

- Keep `plugin/` and its `overlay-template` identity, but replace placeholder behavior with a portable rollback-evidence starter for Claude Code, Pi, and Codex. Refreshing an existing lock/profile now selects this smaller example.
- Move complete schema and anchor coverage to a separately composable `examples/schema-reference/` overlay. Distinguish runtime guidance from suggested or deferred host configuration.
- Add shared author instructions and native usage guides. Test both overlays through the three shipped compiler entry points and pin the upstream System2 release in CI.

## 0.1.1 — 2026-06-15

- Added VERSION-based version sync: `VERSION` at the repo root is the single source of
  truth, propagated into all three manifests via `scripts/sync_version.py` (`make sync-version`).
  CI enforces consistency with `python3 scripts/sync_version.py --check`.
- Added `CONTRIBUTING.md` documenting the versioning and testing workflow.
- Added `Makefile` (`sync-version`, `test`, `clean`) and `.github/workflows/version-check.yml`.

## 0.1.0 — 2026-06-14

Initial release.

- Overlay manifest (`system2.overlay.json`) demonstrating all contribution types:
  orchestrator principles, gate consultations, delegation advisory sources,
  agent prompt sections (all 13 agents, all 22 anchors), agent tools, agent hooks,
  spec required sections, auxiliary agents, MCP servers, and permissions.
- Placeholder content files for every contribution.
- Auxiliary agent example (`template-scout`).
- Smoke tests validating manifest, content, and dry-run composition against System2.
