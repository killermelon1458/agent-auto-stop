# Agent Auto Stop

Agent Auto Stop binds one explicit Codex pane to a short steering prompt. Codex reads the canonical checkpoint procedure from disk after receiving that prompt. Agent Notify owns the weekly allowance meter, threshold deduplication, Pushover alert and detached command. The shim verifies the binding and calls Agent Timer's guarded immediate send. Agent Timer owns the paste and Enter. Codex owns the checkpoint. No new daemon, allowance poll, or scheduler is required.

The [qualification report](QUALIFICATION.md) records live readiness. [Allowance monitoring](ALLOWANCE.md) documents the weekly observation defect and App Server comparison. The [feasibility assessment](FEASIBILITY.md) is the earlier discovery record.

## Current deployment on Obtuse

Production is armed for `pumping:0.0`, pane `%5`, on `/tmp/tmux-1000/default`. The rule `agent-auto-stop-codex-weekly` uses the 3% weekly threshold and both Pushover and the checkpoint command. Passive monitoring is on and active is `when_rules` every 60 seconds. The private binding pins the authenticated local allowance pool and the currently verified foreground Codex process. Check these together from the owning user account:

```bash
/home/obtuse/.local/bin/agent-notify usage
/usr/bin/python3 -m json.tool /home/obtuse/.config/agent-auto-stop/binding.json
/home/obtuse/.local/bin/agent-timer agents --socket /tmp/tmux-1000/default --json
/home/obtuse/.local/bin/agent-timer history --json
```

Notify shows cached observation age, staleness, active reads, fired thresholds and command or alert outcomes. The binding records the socket, pane, process identity and short payload path. Inspect individual execution logs under `/home/obtuse/logs/agent_auto_stop/`. A failure before the shim starts is available through Notify's action status. The private pre-activation configuration backup is `~/.config/agent-notify/config.json.before-auto-stop.tv9xkag3`. Use it as a reference for selective rollback so later unrelated changes are preserved.

## Requirements

Use the installed Agent Notify with `usage` and Agent Timer with `agents --json` and `send --mode steer --message-file`. The shim uses Python 3, Linux `/proc` and `/usr/bin/tmux`. Run it as the user that owns the tmux server and the Notify watcher. On Obtuse, the supported runtime entry point is the executable [in this checkout](agent-auto-stop). Agent Notify runs it from `/` with a minimal environment, so use the absolute paths below. Keep the checkout, document and binding under trusted user ownership. Leave Agent Timer's input guard enabled.

## Inspect and bind

On Obtuse, first check the intended live session from a trusted terminal. Adjust the socket if the intended server is different.

```bash
/usr/bin/tmux -S /tmp/tmux-1000/default list-panes -a \
  -F '#{session_name}:#{window_index}.#{pane_index} #{pane_id} #{pane_current_command}'
/home/obtuse/.local/bin/agent-timer agents --socket /tmp/tmux-1000/default --json
```

The production target on Obtuse is the exact session `pumping`, initially `pumping:0.0` on `%5`. Verify the exact session name, pane ID and intended **assignment** before using them. Similar session names are independent. `agent-auto-stop:0.0` and disposable sockets are qualification targets. `empty` indicates the guard recognizes an empty composer. If `absent`, `draft`, or `unknown` persists, diagnose the screen or use another explicitly authorized, qualified target before arming production. Do not use the Agent Timer guard override.

Create a private binding after production is authorized, and while the intended Codex process is running. This creates the binding and log directory. Binding alone sends no input and adds no notification rule.

```bash
install -d -m 0700 /home/obtuse/.config/agent-auto-stop
/home/obtuse/git/agent-auto-stop/agent-auto-stop bind \
  /home/obtuse/.config/agent-auto-stop/binding.json \
  --timer /home/obtuse/.local/bin/agent-timer \
  --socket /tmp/tmux-1000/default --pane %5 \
  --document /home/obtuse/git/agent-auto-stop/stop-and-compact.prompt.md \
  --log-dir /home/obtuse/logs/agent_auto_stop \
  --rule agent-auto-stop-codex-weekly
```

`bind` refuses to overwrite a binding. It records boot, tmux server, pane and foreground Codex process identity using PIDs and process start times. It reports the observed input state but leaves the delivery decision to Timer. Restarting Codex or tmux, replacing the pane, or moving to a different pane requires a new binding. An allowance reset starts a new deduplication period and keeps a valid binding. `/new`, resume, or changing work in the same Codex process can change the thread without invalidating the binding. Verify the intended recipient before changing threads, and disarm before using the pane for unrelated work. Rebind explicitly when changing the target. The shim's process preflight and Timer's own in-flight checks use separate invocations. A replacement in the gap before Timer resolves the target is still a race in the installed public API. Operator ownership of the pane and disarming before reusing it are part of the deployment.

An optional `--pool` pin rejects commands from other account pools. For the currently pinned production binding, include `--pool` with the verified weekly pool when recreating it. Read the hash locally from Notify’s `usage` output or the previous private binding and verify the account before reusing it. The Notify rule still alerts for any matching pool. `--max-event-age` defaults to 60 seconds from the observation. The shim also rejects an event with a known expired reset. Agent Notify handles allowance calculation and once-per-period deduplication. A rejected or failed action consumes that rule's firing opportunity for its period. No automatic retry follows. Use `--timer-state-home` for disposable test state.

## Enable and inspect production

After explicit production authorization, bind the intended pane as above. The binding sends [the short reference](stop-and-compact.prompt.md). Keep the referenced [canonical procedure](stop-and-compact.md) readable at its absolute path from the target workspace. Check the short-reference and earlier checkpoint results in [qualification](QUALIFICATION.md). The production example keeps passive monitoring on and enables active `when_rules` reads every 60 seconds. Active reads display rounded percentages and will not fire 3% from an active reading of exactly 3%. A precise passive reading can. Account usage, polling and delivery latency make this a best-effort checkpoint.

Inspect current allowance, action status and rule IDs before editing. Let unrelated pending jobs finish because a change to any `usage` field invalidates queued jobs with the old settings digest. Use these commands to stage a private edit:

```bash
notify=/home/obtuse/.local/bin/agent-notify
cfg=/home/obtuse/.config/agent-notify/config.json
"$notify" usage
umask 077
backup="$(mktemp "${cfg}.before-auto-stop.XXXXXX")"
staged="$(mktemp "${cfg}.stage.XXXXXX")"
cp -- "$cfg" "$backup"
cp -- "$cfg" "$staged"
"${EDITOR:-nano}" "$staged"
```

In the staging file, merge only the production command and rule and the preferred `passive` and `active` fields from [notify-rule.example.json](notify-rule.example.json). Preserve Pushover credentials and other settings. If another workflow owns the monitoring fields, coordinate the change before activation. Then validate and replace:

```bash
"$notify" --config "$staged" usage && cmp -s -- "$cfg" "$backup" &&
  mv -- "$staged" "$cfg"
"$notify" usage
/home/obtuse/.local/bin/agent-timer history --json
```

The watcher re-reads configuration. A fresh qualifying observation can fire at activation. Check the Notify command and Pushover lanes separately, review the private shim logs in `~/logs/agent_auto_stop/`, and verify Codex receipt and the checkpoint independently.

The production Notify argv is `/home/obtuse/git/agent-auto-stop/agent-auto-stop deliver /home/obtuse/.config/agent-auto-stop/binding.json`. This consumes the schema-1 event on stdin, verifies its meter, rule, freshness and optional pool, and invokes Timer with the bound socket, pane, document and `--mode steer --json`. `--manual` is for an explicit operator invocation without a Notify event, using a test binding prepared with a harmless document. It still checks process identity and uses Timer's guard.

## Disable, retarget or remove

Disarm the pane binding before editing Notify or changing the pane's assignment:

```bash
binding=/home/obtuse/.config/agent-auto-stop/binding.json
disabled="$(mktemp "${binding}.disabled.XXXXXX")"
mv -- "$binding" "$disabled"
```

An invocation already past preflight may finish. Inspect the logs and pane for a possible test draft. Stage another private edit with the commands above. Remove only command `agent-auto-stop-checkpoint` and rule `agent-auto-stop-codex-weekly`. Restore the previous `usage.passive` and `usage.active` values from the activation backup if this integration owned those changes. Preserve any independently changed monitoring settings. Validate and atomically replace the configuration by the same procedure. Verify with `/home/obtuse/.local/bin/agent-notify usage` that the rule is absent and monitoring is in the intended state. Keep the stable production rule ID when rearming. An already-fired rule stays suppressed in its current allowance period, even after recreating the binding. The next recognized allowance period rearms it automatically. Treat a same-period retry as a separate operator decision because a new rule ID can deliver another instruction immediately.

To retarget, use the exact `bind` command above with the verified replacement `--socket` and `--pane` and restore the production rule only after approval. Re-enabling the same rule during an already-fired period does not rearm it. To remove the integration, remove the disabled binding after review. Retain the checkpoints and evidence as needed.

## Failure and recovery

| Signal | Meaning |
| --- | --- |
| Exit 0, `SUBMISSION_UNVERIFIED` | tmux acknowledged the input. Look for Codex acceptance, a checkpoint on disk and return of control. |
| Exit 4, `UNSAFE_INPUT_STATE` | Timer refused a screen or draft. Inspect which stage failed. No retry or guard bypass is appropriate. |
| Other Timer exits | 1 general, 2 usage/document, 3 target, 5 busy. Inspect Timer's history or error stage. |
| Shim exit 10 | Stale/invalid event, missing pane, or changed identity. Inspect the binding and private log. |
| Shim exit 11 | Runtime/config failure or uncertain subprocess result. Look for a private log. A missing or unreadable binding before logging starts is visible as a failed command in Notify. |
| Notify `unknown` or `timeout` | The worker cannot attest to the outcome. Inspect before retrying or typing in the target. |

The short [steering prompt](stop-and-compact.prompt.md) directs Codex to read the reusable [canonical procedure](stop-and-compact.md). The procedure writes the minimal handoff before gathering an inventory. It names no host tools. Before any optional work it requires the checkpoint and resource duties stated in the agent's global, host and project instructions, so a host with an activity registry, device locks or similar procedures keeps those duties, with a short route to their procedure, in its always-loaded global instructions. If a required procedure is unavailable, the agent keeps the resource and reports the blocker. `tests/test_procedure.py` checks this order and wording without tmux or a model. Checkpoints use an established private writable project location or the authorized workspace and a unique, untracked `checkpoint-*.md` filename. The checkpoint path appears in Codex’s final reply. Start looking in the pumping workspace `/home/obtuse/Documents/Syncthing-Git/pumping-tracker` or its established checkpoint directory. Give a receiving agent the checkpoint path and ask it to verify the filesystem, Git and running-process state before continuing. Keep checkpoints and credentials out of version control.

## Qualification

The opt-in suite starts a disposable tmux server, creates two mock Codex panes, and uses isolated Notify config, rollout and SQLite state. It uses real installed workers and Timer, without model calls or real Pushover traffic. On Obtuse it can run from a transient user unit to exercise the background environment.

```bash
systemd-run --user --wait --pipe --collect --quiet \
  /usr/bin/env AGENT_AUTO_STOP_LIVE_TEST=1 PYTHONDONTWRITEBYTECODE=1 \
  /usr/bin/python3 -m unittest discover -s /home/obtuse/git/agent-auto-stop/tests -v
```

For a real Codex test, bind an isolated pane to a short reference to a harmless Markdown file. Keep the unique acknowledgment in the referenced file so the receipt proves Codex read and executed it. The synthetic Notify path or `deliver --manual` can submit the short prompt. Inspect Timer, the receipt and Codex’s terminal turn independently. For a completion test use the native Stop hook and a distinctive project or reply marker. Keep harmless tests out of pumping.

For an opportunistic threshold test, use a separate test binding, rule and command, and a harmless acknowledgment document. The installed `agent-notify usage-refresh` can establish the initial remaining amount without changing cached state or starting a model turn. Run only if guarded delivery works and legitimate qualification work remains. Select the integer threshold about one percentage point below a fresh weekly reading. Use the command action alone to avoid a live Pushover message, or explicitly approve and label any notification test. Check the observer, worker, injection and acknowledgment separately. Remove both temporary entries and disarm the test binding when remaining work finishes. A crossing that did not occur naturally remains pending.
