# Changelog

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
