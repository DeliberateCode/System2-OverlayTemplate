# Working on System2 overlays

This repository authors overlay **inputs**; it does not install or run the System2 pipeline on itself. Read [the shared authoring contract](docs/authoring.md) before changing an overlay and [Contributing](CONTRIBUTING.md) before testing or changing versions.

- `plugin/` is the one portable starter used by Claude Code, Pi, Codex, and Antigravity. Its required behavior must be visible in all four outputs with no deferred declarations.
- `examples/schema-reference/` is a separate, exhaustive demonstration. Its declared tools/hooks and MCP/permission examples have explicitly tested limitations. Do not copy them into the starter by default.
- Edit source Markdown and manifests, not generated orchestrator files, workspace skills, lock files, System2 itself, or host settings. Preserve the starter path for saved profiles and existing Claude marketplace installs.
- Run `make test` and `python3 scripts/sync_version.py --check`. Test observable role and workflow guidance, not just a successful compiler exit. Keep live-harness results separate from compiler results.
