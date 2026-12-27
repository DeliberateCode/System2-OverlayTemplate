# Complete overlay schema example

This directory is a second, independent overlay (`schema-reference`). Its domain is tracing engineering claims back to evidence. Preview this directory using any [harness walkthrough](../../docs/use.md); no Claude, Pi, Codex, or Antigravity packaging metadata is required here. Start new overlays from [`plugin/`](../../plugin/system2.overlay.json), not by assuming every entry below is necessary or active.

Browse the [manifest](system2.overlay.json) alongside its content:

| Source | What it illustrates |
|---|---|
| `contributions/orchestrator/` | An operating principle and a Gate 1 pre-delegation consultation. |
| `contributions/agents/` | All 22 anchors across all 13 pipeline roles. Executor safety is inline; the other entries have a summary and file pointer on Claude. Pi, Codex, and Antigravity embed each full body in its role skill. |
| `spec` in the manifest | Required headings in context, requirements, design, and tasks. |
| `delegation.advisory_sources` | Optional lookup with an explicit fallback when the index is unavailable. |
| `agents/template-scout.md` | Auxiliary role with Claude frontmatter and a self-contained body for every host. |
| `agents.executor.tools`, `agents.executor.hooks` | One optional tool and one no-op `PostToolUse` example. Both are **deferred on all four targets**. Composition does not run `hooks/post-edit-check.py`. |
| `mcp_servers`, `permissions` | A hypothetical index and a read-permission suggestion. Claude renders these as text; Pi, Codex, and Antigravity report them deferred. No executable is provided, no server is started and no permission is granted. |

**Expected preview:** two deferred scopes on Claude; four on Pi, Codex, and Antigravity (one declaration per scope). Deferred means *not applied*, not “installed but inactive.” Don't silence these warnings. Do not register an example server or change host trust settings to make the report look clean. See [Authoring](../../docs/authoring.md) for the portable alternative.

