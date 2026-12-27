# Contributing

## Automated verification

Use Python 3.11+ and a checkout of [System2](https://github.com/DeliberateCode/System2) at `../System2`, or set `SYSTEM2_ROOT` to its path. This checkout is a **test dependency**; a user composing an overlay uses their installed System2 instead. CI pins the upstream commit in [the workflow](.github/workflows/version-check.yml) so a moving branch cannot change the authoring contract unnoticed.

```sh
# If a sibling checkout is not already present:
git clone https://github.com/DeliberateCode/System2.git ../System2
git -C ../System2 checkout 8441fbb911ef449f09a87bb62339e16b938bd017
make test
python3 scripts/sync_version.py --check
# To test another revision, point at its checkout:
SYSTEM2_ROOT=/absolute/path/to/System2 make test
```

The stdlib suite uses temporary projects and homes. It invokes Claude's shipped `plugin/scripts/composer.py` CLI and the Pi, Codex, and Antigravity bundled `distributions/<target>/compiler/run.py` launchers in workspace mode. It checks preview without writes, actual workflow and role text, applied versus deferred guidance, doctor, refresh from changed source, coexisting targets, and uninstall. It compares the exhaustive example with the upstream anchor map. No installed harness, network, or model credentials are needed after checkout.

When adapting the starter, update the ID prefix in `test_identity_and_ids`, the behavior in `test_portable_starter`, and the changed-source check to match your domain. Keep the per-target projection checks. If dropping the exhaustive example or optional Claude packaging in a fork, remove the corresponding test expectations and version-sync entries too; the shared `plugin/system2.overlay.json` is required regardless of packaging. When changing the upstream pin, inspect changes to the schema and target projections and rerun both examples before accepting new expectations.

## Manual acceptance in a real harness

Compiler tests do **not** prove that a live parent handed the right guidance to a specialist. Before release, use a disposable project in each installed harness; record the harness/System2 versions, command, and observed result (or `not run`). Don't reset a user's real project to perform this check.

1. In the project, write a tiny sample migration note: “This change converts stored dates. A rollback command is documented but has not been tested.” Do not touch a real database. Compose the starter and start a fresh conversation using the [host walkthrough](docs/use.md).
2. Ask the **normal System2 orchestrator**, not a base role skill directly: “Delegate a read-only review of the migration note to the code-reviewer. Return the reviewer's finding about recovery; don't run a migration.” Don't supply the overlay rule in the request.
3. Confirm a specialist was actually delegated to. On Claude, inspect the handoff for the inline review criterion. On Pi, check it used the composed reviewer skill; on Codex, check the thread received its guidance. On Antigravity, verify the native reviewer received the composed rule. The reviewer should distinguish an **untested** recovery path from a failed one, and not claim rollback was verified. A plausible parent-only answer is not a pass. Report unavailable delegation as a blocker.
4. Preview and approve uninstall in that host. Start a fresh conversation and confirm doctor no longer reports the overlay as active. The other hosts' active compositions, if any, should be unchanged.

## Versioning

`VERSION` is the single release version for both overlay manifests and the optional Claude package/marketplace metadata. Edit it, run `make sync-version`, review the changed manifests and update `CHANGELOG.md`. Do not change `schema_version` when bumping the release. CI runs the read-only sync check and the four-target composition suite.

