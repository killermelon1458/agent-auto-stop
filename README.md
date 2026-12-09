# Agent Auto Stop

Agent Auto Stop binds one explicit Codex pane to one checkpoint document. Agent Notify owns the weekly allowance meter, threshold deduplication, Pushover alert and detached command. The shim verifies the binding and calls Agent Timer's guarded immediate send. Agent Timer owns the paste and Enter. Codex owns the checkpoint. No new daemon, allowance poll, or scheduler is required.

The [qualification report](QUALIFICATION.md) records live readiness. [Allowance monitoring](ALLOWANCE.md) documents the weekly observation defect and App Server comparison. The [feasibility assessment](FEASIBILITY.md) is the earlier discovery record.

## Requirements

Use the installed Agent Notify with `usage` and Agent Timer with `agents --json` and `send --mode steer --message-file`. The shim uses Python 3, Linux `/proc` and `/usr/bin/tmux`. Run it as the user that owns the tmux server and the Notify watcher. On Obtuse, the supported runtime entry point is the executable [in this checkout](agent-auto-stop). Agent Notify runs it from `/` with a minimal environment, so use the absolute paths below. Keep the checkout, document and binding under trusted user ownership. Leave Agent Timer's input guard enabled.

## Inspect and bind

On Obtuse, first check the intended live session from a trusted terminal. Adjust the socket if the intended server is different.

```bash
/usr/bin/tmux -S /tmp/tmux-1000/default list-panes -a \
  -F '#{session_name}:#{window_index}.#{pane_index} #{pane_id} #{pane_current_command}'
/home/obtuse/.local/bin/agent-timer agents --socket /tmp/tmux-1000/default --json
```

The discovery target was `agent-auto-stop:0.0`, `%11`. Verify both names and the intended **assignment** before using them. `empty` indicates the guard recognizes an empty composer. If `absent`, `draft`, or `unknown` persists, diagnose the screen or use another explicitly authorized, qualified target before arming production. Do not use the Agent Timer guard override.

Create a private binding after production is authorized, and while the intended Codex process is running. This creates the binding and log directory. Binding alone sends no input and adds no notification rule.

```bash
install -d -m 0700 /home/obtuse/.config/agent-auto-stop
/home/obtuse/git/agent-auto-stop/agent-auto-stop bind \
  /home/obtuse/.config/agent-auto-stop/binding.json \
  --timer /home/obtuse/.local/bin/agent-timer \
  --socket /tmp/tmux-1000/default --pane %11 \
  --document /home/obtuse/git/agent-auto-stop/stop-and-compact.md \
  --log-dir /home/obtuse/logs/agent_auto_stop \
  --rule agent-auto-stop-codex-weekly
```

`bind` refuses to overwrite a binding. It records boot, tmux server, pane and foreground Codex process identity using PIDs and process start times. It reports the observed input state but leaves the delivery decision to Timer. Restarting Codex or tmux invalidates the binding. `/new`, resume, or a reassigned task inside the same process can change the assignment without changing its PID. Disarm before changing threads or assignments and rebind explicitly. The shim's process preflight and Timer's own in-flight checks use separate invocations. A replacement in the gap before Timer resolves the target is still a race in the installed public API. Operator ownership of the pane and disarming before reusing it are part of the deployment.

An optional `--pool` pin rejects commands from other account pools. Read the hash locally from Notify's `usage` output and verify the account before enabling a pin. The Notify rule still alerts for any matching pool. `--max-event-age` defaults to 60 seconds from the observation. The shim also rejects an event with a known expired reset. Agent Notify handles allowance calculation and once-per-period deduplication. A rejected or failed action consumes that rule's firing opportunity for its period. No automatic retry follows. Use `--timer-state-home` for disposable test state.

## Enable and inspect production

After the user authorizes activation and both weekly meter correctness and guarded live delivery are qualified:

1. Check `/home/obtuse/.local/bin/agent-notify usage` for a fresh `codex` weekly bucket, the expected pool, and pending jobs. Editing any `usage` settings changes the digest for outstanding queued actions. Let unrelated pending jobs finish before changing the rule.
2. Create the binding above. Review the checkpoint destination under the receiving agent's workspace permissions. Test with a separate binding and a harmless document first.
3. Back up `/home/obtuse/.config/agent-notify/config.json` privately. Merge only `usage.commands["agent-auto-stop-checkpoint"]` and rule ID `agent-auto-stop-codex-weekly` from [notify-rule.example.json](notify-rule.example.json), preserving Pushover credentials, existing settings and other rules. Validate the whole merged file with `/home/obtuse/.local/bin/agent-notify --config /absolute/path/to/private-staging.json usage`. Keep the new config user-owned and mode 0600, and atomically rename it over the original from the same directory. The watcher re-reads configuration. A fresh reading at or below **3% remaining** can fire immediately.
4. Inspect the same `usage` command for firing and action statuses. The `command` exit status identifies shim/Timer results, while `pushover` records the separate transport outcome. Find shim JSON-line logs in `~/logs/agent_auto_stop/`. Use `/home/obtuse/.local/bin/agent-timer history --json` for Agent Timer's records. If a record includes a Timer log path, it shows where delivery stopped. Verify actual Codex receipt and the resulting checkpoint independently.

The production Notify argv is `/home/obtuse/git/agent-auto-stop/agent-auto-stop deliver /home/obtuse/.config/agent-auto-stop/binding.json`. This consumes the schema-1 event on stdin, verifies its meter, rule, freshness and optional pool, and invokes Timer with the bound socket, pane, document and `--mode steer --json`. `--manual` is for an explicit operator invocation without a Notify event, using a binding prepared with a harmless document. It still checks process identity and uses Timer's guard.

## Disable, retarget or remove

1. Move `binding.json` to a uniquely named private disabled path before reusing the pane. A command already past preflight can still finish. Inspect Notify action outcomes and Timer logs for an in-flight delivery. If a post-paste failure occurred, check the pane for a draft before typing.
2. Remove only the integration command and rule IDs from the Notify JSON through the same validated atomic edit. Verify they are absent with `agent-notify usage`. Keep unrelated notifications, services and state. Re-enabling the same rule during an already-fired period does not rearm it.
3. To retarget, use `bind` with a new explicit pane and review its identity before enabling. To remove the integration, remove the disabled binding and optional runtime logs once reviewed. The checkout, checkpoints, and upstream tools can be retained independently.

## Failure and recovery

| Signal | Meaning |
| --- | --- |
| Exit 0, `SUBMISSION_UNVERIFIED` | tmux acknowledged the input. Look for Codex acceptance, a checkpoint on disk and return of control. |
| Exit 4, `UNSAFE_INPUT_STATE` | Timer refused a screen or draft. Inspect which stage failed. No retry or guard bypass is appropriate. |
| Other Timer exits | 1 general, 2 usage/document, 3 target, 5 busy. Inspect Timer's history or error stage. |
| Shim exit 10 | Stale/invalid event, missing pane, or changed identity. Inspect the binding and private log. |
| Shim exit 11 | Runtime/config failure or uncertain subprocess result. Look for a private log. A missing or unreadable binding before logging starts is visible as a failed command in Notify. |
| Notify `unknown` or `timeout` | The worker cannot attest to the outcome. Inspect before retrying or typing in the target. |

The reusable [instruction](stop-and-compact.md) writes the minimal handoff before gathering an inventory. Checkpoints use an established private writable project location or the authorized workspace and a unique, untracked `checkpoint-*.md` filename. Give a receiving agent the checkpoint path and instruct it to verify the actual filesystem, Git and running-process state before continuing. Keep checkpoints and credentials out of version control.

## Qualification

The opt-in suite starts a disposable tmux server, creates two mock Codex panes, and uses isolated Notify config, rollout and SQLite state. It uses real installed workers and Timer, without model calls or real Pushover traffic. On Obtuse it can run from a transient user unit to exercise the background environment.

```bash
systemd-run --user --wait --pipe --collect --quiet \
  /usr/bin/env AGENT_AUTO_STOP_LIVE_TEST=1 PYTHONDONTWRITEBYTECODE=1 \
  /usr/bin/python3 -m unittest discover -s /home/obtuse/git/agent-auto-stop/tests -v
```

For a real Codex test, bind the explicitly authorized pane to a short harmless Markdown message with a unique acknowledgment marker. Use `deliver --manual`, inspect the Timer result, and check for the marker in Codex output or a controlled receipt file. Run it during legitimate work when the normal composer is recognized. Never treat tmux submission as proof of application receipt.

For an opportunistic threshold test, use a separate test binding, rule and command, and a harmless acknowledgment document. Run only if guarded delivery works and legitimate qualification work remains. Select the integer threshold about one percentage point below a fresh weekly reading. Use the command action alone to avoid a live Pushover message, or explicitly approve and label any notification test. Check the observer, worker, injection and acknowledgment separately. Remove both temporary entries and disarm the test binding when remaining work finishes. A crossing that did not occur naturally remains pending.
