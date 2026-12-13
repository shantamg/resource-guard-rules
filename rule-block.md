<!-- resource-gate rules: begin -->
## Host resources (enforced by `gate`)

| Rule | What enforces it |
| --- | --- |
| Run heavy commands (test suites, `tsc`/check, lint, builds, installs, Playwright, Blender, training) as `gate run '<cmd>'`. | A PreToolUse hook denies the unwrapped command and prints the exact `gate run` line. Active for Claude and Codex. |
| If `gate run` refuses, choose: `gate run --wait '<cmd>'` (blocks, then runs), a narrower command (one test file), `hc send <holder>`, or another host. | The refusal lists the host's numbers, slot holders and these options. |
| Start long background jobs with `gate job <name> '<cmd>'`, not `nohup` or `systemd-run`. | The hook denies `systemd-run`. A job runs at low CPU priority and holds the background slot. |
| Don't start new agent sessions on an overloaded host. | `herdr-spawn` and the hook run `gate check spawn` on the target host. |
| Don't write private lock scripts (`heavy.sh`, `flock heavy.lock`). | The hook sees through them. `gate status` shows every holder. |

`gate status` shows the host. Operator kill switch: `gate off "reason"`. Undo: `~/.local/share/herdr-tools/resource-gate-undo.md`.
<!-- resource-gate rules: end -->
