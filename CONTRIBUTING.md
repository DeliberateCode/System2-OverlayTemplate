# Contributing to System2-OverlayTemplate

## Versioning

`VERSION` at the repository root is the single source of truth for the overlay version. The three manifests (`.claude-plugin/marketplace.json`, `plugin/.claude-plugin/plugin.json`, and `plugin/system2.overlay.json`) are kept in sync from it — never edit their version fields by hand.

After editing `VERSION`, sync all manifests and commit the result:

```bash
make sync-version
git add VERSION .claude-plugin/marketplace.json plugin/.claude-plugin/plugin.json plugin/system2.overlay.json
git commit -m "Bump version to $(cat VERSION)"
```

CI will fail if the manifests are out of sync with `VERSION`. To verify locally without writing changes:

```bash
python3 scripts/sync_version.py --check
```

## Testing

Smoke tests validate the manifest, content files, and dry-run composition against System2, which must be cloned alongside this repo at `../System2`:

```bash
make test
# or: python3 tests/test_compose_smoke.py
# or: pytest tests/
```
