# Use an overlay in a project

Install the **base System2** distribution using the linked host guide. The overlay itself is data: keep its checked-out source at a stable path. Compose from a separate, trusted target project. Below, substitute the absolute path to the starter's `plugin/` directory. `--uninstall` takes the manifest **name**, not the directory name.

Each write request previews first. Review the files, contributions, and warnings, then approve or cancel. If inputs change, preview again. Do not bypass a warning or broaden host permissions to make an overlay work. For the exhaustive reference, substitute `examples/schema-reference/` and uninstall `schema-reference`.

## Claude Code

[Install System2 for Claude Code](https://github.com/DeliberateCode/System2/blob/main/docs/installation/claude-code.md), restart, run `/system2:init` in the target project and restart as instructed. Init is base-only; it's not how to apply or refresh the overlay.

```text
/system2:compose --dry-run /absolute/path/to/checkout/plugin
/system2:compose /absolute/path/to/checkout/plugin
```

After approval, start a fresh Claude Code session in the project and describe your task. The generated `CLAUDE.md` points to any non-inline guidance under `.system2/overlays/overlay-template/`; the auxiliary role is in `.claude/agents/`. System2 tracks this composition in `spec/overlay-manifest.lock`.

```text
/system2:doctor
/system2:compose --from-lock --dry-run
/system2:compose --from-lock
/system2:compose --uninstall overlay-template
```

Removing the last overlay restores base System2 instructions. Do not compose into an unrelated, caller-maintained `CLAUDE.md` without reviewing and backing it up.

## Pi

[Install System2 for Pi](https://github.com/DeliberateCode/System2/blob/main/docs/installation/pi.md). Use Pi 1.6.0+ and Python 3.11+ for overlay commands. Restart Pi or `/reload`; use the compiler included with System2.

```text
/system2-compose --dry-run /absolute/path/to/checkout/plugin
/system2-compose /absolute/path/to/checkout/plugin
```

After approval, start a new conversation in the project and invoke `/system2 <your task>`. The installed prompt checks the project composition, then uses `.system2/pi/.pi/prompts/system2.md`. Its role paths refer to the composed skills under `.system2/pi/.pi/skills/`. The Pi specialist reads the role file for its handoff; don't install another Pi agent for the overlay scout.

```text
/system2-doctor
/system2-compose --from-lock --dry-run
/system2-compose --from-lock
/system2-compose --uninstall overlay-template
```

## Codex

[Install System2 for Codex](https://github.com/DeliberateCode/System2/blob/main/docs/installation/codex.md), restart Codex, and use Python 3.11+ for overlay commands. No project init or custom agent installation is needed.

```text
$system2:system2-compose --dry-run /absolute/path/to/checkout/plugin
$system2:system2-compose /absolute/path/to/checkout/plugin
```

After approval, start a new conversation and invoke `$system2:system2` with your task. It checks the project composition, then uses `.system2/codex/skills/system2/SKILL.md`. The parent passes the composed role guidance under `.system2/codex/skills/` to a fresh subagent thread; these files are not separately registered Codex plugins.

```text
$system2:system2-doctor
$system2:system2-compose --from-lock --dry-run
$system2:system2-compose --from-lock
$system2:system2-compose --uninstall overlay-template
```

## Antigravity (`agy`)

[Install System2 for Antigravity](https://github.com/DeliberateCode/System2/blob/main/docs/installation/antigravity.md) with Python 3.11+ available. Run this in your terminal:

```sh
agy plugin install https://github.com/DeliberateCode/System2/tree/main/distributions/antigravity
```

In an Antigravity conversation in the target project, preview and apply the starter:

```text
/system2-compose --dry-run /absolute/path/to/checkout/plugin
/system2-compose /absolute/path/to/checkout/plugin
```

After approval, start a fresh conversation and invoke `/system2 <task>`. System2 reads `.system2/antigravity/skills/system2/SKILL.md` and uses the composed role guidance when delegating to native subagents.

```text
/system2-doctor
/system2-compose --from-lock --dry-run
/system2-compose --from-lock
/system2-compose --uninstall overlay-template
```

## Reuse and recovery

Pi, Codex, and Antigravity maintain separate `.system2/<target>/` trees and locks. None of these targets updates `CLAUDE.md` or host settings. Removing the last overlay returns that target to the installed base workflow. If doctor reports stale or missing sources, restore the source path or preview composition with the intended complete overlay set. Do not edit generated prompts, skills, or locks. Start a new conversation after changing the active set.

A project can supply paths using `.system2/overlays.json` (`{"overlays":["../my-overlay/plugin"]}`); this input is not an activation or a lock. Saved profiles share a user-level path store, not the compiled output. Keep source directories available for refresh, and preview the same profile separately in each target. See [System2 overlays and profiles](https://github.com/DeliberateCode/System2/blob/main/docs/overlays.md).

