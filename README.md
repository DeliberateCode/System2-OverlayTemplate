# System2 Overlay Template

Write one overlay for [System2](https://github.com/DeliberateCode/System2) and use it from **Claude Code, Pi, Codex, or Antigravity (`agy`)**. An overlay is a directory containing `system2.overlay.json` and the files it references. System2 composes that source into the workflow and role instructions used by the chosen harness. It does not install new permissions or replace the base gates.

## Start here

| Directory | Use it for |
|---|---|
| [`plugin/`](plugin/system2.overlay.json) | **Start a new overlay here.** A small, working example for changes to persisted data. Every declared contribution is delivered by all four harnesses. |
| [`examples/schema-reference/`](examples/schema-reference/README.md) | Look up an example of every contribution type and all 22 anchors across the 13 pipeline roles. This is a **separate** composable overlay, including intentionally deferred host configuration examples. |

The starter follows one rule through a change: **a rollback plan is not evidence that recovery works**. Gate 4 checks the plan before approval. The executor records the observed recovery result (or says why the check was not run); the reviewer compares it with the plan. An optional read-only scout locates existing evidence. There is no rollback hook and no permission grant.

### Try it

1. Install **System2** for your harness. Obtain this repository as a local directory; Pi, Codex, and Antigravity need neither a separate overlay package nor a Claude plugin installation.
2. Open a **disposable target project**, not the template checkout. Preview the **absolute path to `plugin/`**, not the repository root:

   | Claude Code | Pi and Antigravity | Codex |
   |---|---|---|
   | `/system2:compose --dry-run /path/to/checkout/plugin` | `/system2-compose --dry-run /path/to/checkout/plugin` | `$system2:system2-compose --dry-run /path/to/checkout/plugin` |

3. Check that the report names `overlay-template` and has **no deferred contributions**. To apply, repeat without `--dry-run`, review the preview and approve. See the [harness walkthroughs](docs/use.md) for setup, activation, doctor, refresh, and removal. Compose separately for each harness you use; installing System2 is not the same as activating an overlay.

### Build your own

Clone or fork the template. Follow the [authoring guide](docs/authoring.md) to change the identity, write your domain rules, choose anchors, and test the result. Copy only the contributions you need. The starter's `plugin/` path also remains the installable unit for the optional Claude marketplace wrapper.

| Where a rule goes | Claude Code | Pi | Codex and Antigravity |
|---|---|---|---|
| Gate, principle, advisory source, required spec section | Composed `CLAUDE.md` instructions | Composed workflow prompt | Composed orchestrator skill |
| Specialist prompt section | Full text or summary + local file pointer in delegation instructions | Full body in the workspace role skill handed to a Pi specialist | Full body in the workspace role skill provided to a Codex thread or Antigravity subagent |
| Auxiliary role | `.claude/agents/<name>.md` | Additional role skill, body only | Additional role skill, body only |
| Agent tool or hook declaration | Deferred | Deferred | Deferred |
| MCP or permission declaration | Suggestion in `CLAUDE.md`, not registration | Deferred | Deferred |

The host controls execution, tools, and trust. A required spec section is an instruction to the workflow, not a change to an existing spec or a programmatic check. Do not describe advisory guidance as enforced policy.

**Updating from 0.1.x?** `plugin/` and the manifest name `overlay-template` are stable, but their contents have changed from exhaustive placeholders to the rollback starter. A profile or lock pointing there will select the **new starter** on its next approved composition. To study all types, preview `examples/schema-reference/` instead (manifest name `schema-reference`). Review your saved overlay set before reactivating; do not hand-edit a lock. A derived overlay with its own domain content need not overwrite that content or adopt the example rules.

See [Contributing and verification](CONTRIBUTING.md) for the compiler tests and the manual live-harness check. MIT licensed.

