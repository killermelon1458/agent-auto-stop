# Qualification on Obtuse

## Short reference and pumping activation

On December 8, 2026 CST, verified Agent Notify `5267083` and Agent Timer `52aa227` (docs `8a6c933`) remained installed. The production payload is the 113-character [short reference](stop-and-compact.prompt.md). It requests immediate execution of the [canonical checkpoint procedure](stop-and-compact.md) from disk. The canonical procedure is unchanged.

### What failed at 58×26 before

Timer's earlier `now-5dcfbdf411d3` passed target verification, found the composer empty, and pasted. Its **post-paste, pre-Enter screen check** required a recognizable `draft`; the classifier returned `absent`, so Timer emitted `UNSAFE_INPUT_STATE`, exit 4, and sent no Enter. An empty draft would have produced a different diagnostic. The draft became visible when the same pane enlarged. The log did not record whether the frame was clipped or a cursor visibility, stability or cursor-in-frame predicate failed at that instant. A read-only replay of an upstream shaded-draft fixture reproduced `draft → absent` by removing its upper frame boundary. That demonstrates a plausible clipping failure, not a recording of the original screen. [Timer classifier and cursor checks](/home/obtuse/git/agent-timer/agent-timer/agent-timer.py:529) · [Post-paste check](/home/obtuse/git/agent-timer/agent-timer/agent-timer.py:831)

### Small-viewport file reference qualification

- Ran one real Codex turn in a disposable **58×26 shaded-composer** pane. Used the actual installed watcher, isolated SQLite/rollout state and a synthetic weekly observation at exactly 3%, with a command-only rule. The shim passed a 125-character short reference to the installed Timer under its normal guard. Timer delivery `now-c367135ea748` verified the empty composer, pasted and submitted Enter. The command worker finished with exit 0.
- The Codex rollout recorded that exact short reference at **05:18:26.559 UTC**. Codex read the harmless Markdown file, checked that the canonical production file was readable and nonempty, and wrote the exact marker `AAS-SHORT-7D21 FILE-READ-41DE`, which was specified only in the referenced file. The turn completed successfully at **05:18:33.105 UTC** with that marker in its final reply. An initial evidence collector expected the legacy user-message event shape. The v2 rollout records, tool calls and receipt verified the same turn without a retry or another model turn.
- The real installed native Stop path reserved the completion for that exact session and turn in Notify's normal database. The expected alert is **Codex · Assignment completed**, project **AAS-SHORT-7D21**, with the matching marker if summaries are shown. Notify records that reservation before the Pushover POST, so the operator's device is the evidence of handset receipt. No separate requested notification was sent.
- The disposable watcher and tmux server stopped. No window-sizing change was needed on an existing session. Private test evidence is at `/tmp/aas-short.HltCZv/result.json` and the linked Timer log in that record. No harmless or actual checkpoint instruction was sent to pumping.

### Production activation

Activated at **05:21:13 UTC on December 9** for the sole verified Codex pane in the exact session `pumping`: **`pumping:0.0`, pane `%5`**, socket `/tmp/tmux-1000/default`, Codex PID 3339797. Verified the canonical file is readable through that process's filesystem root. Pumping's workspace was `/home/obtuse/Documents/Syncthing-Git/pumping-tracker` and its viewport was 58×26. The binding at `~/.config/agent-auto-stop/binding.json` uses the short reference, steering, and the verified local meter's account pin.

Agent Notify rule `agent-auto-stop-codex-weekly` matches Codex bucket `codex`, weekly only, at **3% remaining**, and has both `pushover` and `agent-auto-stop-checkpoint` actions. Passive is enabled, active is `when_rules` at **60 seconds**, and Notify retains its normal threshold deduplication. The activation preflight showed **11% weekly** and **53% five-hour** from an authenticated refresh. The existing watcher logged a successful post-activation background read; diagnostics showed both windows fresh at 11% and 53%, with no fired thresholds or pending actions. Verified the binding still identified the same foreground process and that unrelated configuration was preserved. There is no five-hour checkpoint rule. The natural production crossing is the first live operational trigger. No crossing was manufactured. Neither dependency source nor its executable was changed.

Inspect freshness, rules, last active read, and action outcomes with `/home/obtuse/.local/bin/agent-notify usage`; inspect Timer history and shim logs under `~/logs/agent_auto_stop/`. The [runbook](README.md) covers disabling, rearming and retargeting. A restart or pane replacement needs a new binding. An ordinary allowance reset needs no rebind. A Codex `/new` can retain the same process and binding, so the operator must verify the intended assignment before changing threads. Short delivery reduces viewport sensitivity. A modal, draft or racing screen can still cause a safe refusal, and 3% remains a best-effort margin.

## Final integration requalification on December 8, 2026 CST

### Installed compatibility and verified receipt

- Agent Notify installed executable SHA-256 prefix `19e97520d31e` matches checkout commit `5267083`. Agent Timer installed prefix `5e07a59933d3` matches implementation `52aa227`; checkout `8a6c933` documents the updated guard. The Obtuse [system reference](/home/obtuse/Documents/system_documention/system_info_obtuse_12-05-2026.md:3984) and upstream [Notify monitoring settings](/home/obtuse/git/agent-notify/README.md:510) and [Timer composer qualification](/home/obtuse/git/agent-timer/agent-timer/COMPOSER_RECOGNITION_QUALIFICATION.md) were checked. The upstream source and executables were read-only throughout.
- Re-ran the opt-in suite using the actual installed runtimes in a transient systemd user service. **Four tests passed in 26.334 seconds.** The mock receiver now places its cursor inside the composer, as the updated guard requires. The reset fixture includes a sufficient usage drop for a real early reset and checks one-second jitter before the 3% equality test. The first run exposed the old reset fixture assumption. No shim change or additional allowance process was needed.
- Confirmed the designated launch still matched `agent-auto-stop:0.0` on `/tmp/tmux-1000/default`, pane `%11`, Codex PID 2772207. The updated Timer identified an empty composer during active work. The first guarded live message reached the active turn, but a shell-quoting mistake blanked the test's two acknowledgment fields. A longer corrected message at 58×26 passed the pre-paste check but failed the pre-key check and left its own draft, which was verified and cleared. Once only this test window was temporarily enlarged to 120×48, a shorter acknowledgment message delivered through the real shim in `steer` mode.
- Confirmed processing for delivery `now-31f4bd0b7d9c`. Timer reported its usual `SUBMISSION_UNVERIFIED` at **04:31:22.616 UTC**. The Markdown arrived as an application user message, and the receiving turn wrote the requested marker to `/tmp/agent-auto-stop-final.3HF062/handshake.received` at **04:31:28.878 UTC**. This verifies application receipt and processing separately from tmux. No guard override was used.

### Active and passive monitoring

Verified the [production example](notify-rule.example.json) against the installed schema. It keeps `usage.passive: true` and uses `usage.active.mode: when_rules`, `interval_seconds: 60`, and an absolute Codex path. The live watcher reported eligibility with the temporary Codex rule, successful reads at 04:30:51.707 and 04:31:54.129 UTC, and no recent failures at the second read. The fresh weekly cache remained sourced from a passive rollout at 13% with the canonical reset `1797203102`, reported reset `1797203101`, and increasing jitter reconciliation counts. That verifies observed recovery from the earlier stale-meter failure. The active interval is measured with watcher scheduling and request time, and failures can back off. A reported active 3% does not fire the 3% rule because Notify adds a 0.5-point uncertainty allowance. An active integer reading of 2% can fire, as can a sufficiently fresh precise passive 3% reading through the same rule and deduplication state.

### Opportunistic crossing and final checkpoint

A fresh authenticated read showed 13% weekly remaining. The production watcher ran a temporary command-only 12% rule during remaining qualification, with a uniquely identifiable harmless document and no live Pushover. The weekly meter was still 13% at removal, with no fired threshold, queued action, or receipt. Natural crossing remains pending. Removed the test binding and restored the original Notify configuration byte-for-byte. Final diagnostics confirmed passive on, active off, no threshold rules and no action outcomes. The 3% production rule was never configured.

The final exercise uses a disposable watcher and synthetic 97%-used weekly observation to run the installed Notify command worker, this checkout's shim, the unchanged Timer guard and the real `stop-and-compact.md` document against the designated Codex session. The command-only rule, fake account scope, config and SQLite state are isolated. No synthetic event reaches the production watcher. The private test runner writes its execution evidence to `/tmp/agent-auto-stop-final.3HF062/checkpoint-test/result.json` and restores the original tmux sizing policy. Codex's new private workspace checkpoint and return of control are the completion evidence. They can be inspected independently of the last tmux status. This report records the planned final action before the stop document ends the turn.

### Production decision

The intended threshold remains **3% weekly remaining** and requires operator approval to activate. This is best effort. Both sources can lag rapid usage, other sessions share the meter, active fallback can defer until 2% displayed, and a polling interval plus backoff, action scheduling and the two-second Timer dwell all consume headroom. A short screen, draft, modal, or cursor change can make either guard phase refuse. Even successful live delivery with headroom cannot establish time to checkpoint during near-limit work. Qualify the actual pane and document at its operating dimensions and retain earlier persistent work-state updates. If operators need a stronger margin, select and validate a higher threshold explicitly. The [runbook](README.md) provides binding, activation, inspection, disablement and retargeting commands.

## Historical qualification before upstream fixes

The shim is implemented and qualified against an isolated receiver and the installed Agent Notify workers. Guarded delivery to the designated live Codex pane is blocked by the installed Agent Timer's composer classifier. Production is disabled. [Supplemental allowance discovery](ALLOWANCE.md) identified a second production gate in Notify’s weekly reset handling.

## Runtime and scope

- Obtuse reference used `~/Documents/system_documention/system_info_obtuse_12-05-2026.md`, especially the Git conventions and the December 8 Notify and Timer entries. The project is on local `main`. The checkout is the proposed runtime entry point. Nothing was published.
- Installed Agent Notify and Agent Timer matched the hashes from discovery, `b8d1586dcda0…` and `6602138f8ff5…`. Both upstream checkouts and binaries were read-only for this assignment. No persistent service, executable outside the checkout, notification configuration, or host behavior was changed. The live system reference did not require an update.
- Implementation uses an explicit pane ID, socket, pinned boot/server/pane/Codex process identity, reviewed document path, and separate test or production rule ID. It uses the default Timer guard and steering Enter. It defaults to a 60-second cutoff for automatic events, chosen to limit how long a queued trigger can sit before an operator would reasonably consider it stale. This is a shim freshness policy and provides no promise about the upstream meter's freshness.

## Stages A and B — verified without model calls

Ran the opt-in suite under a transient systemd user unit on Obtuse. Four tests passed in 22.157 seconds.

| Test | Evidence |
| --- | --- |
| Manual exact-byte delivery | Real shim and installed Timer under the stripped Notify environment and cwd `/`. Correct bracketed-paste bytes including UTF-8, blank lines, indentation, CRLF normalization and one Enter. A second document comparable to the full checkpoint size also arrived intact. Neighbor received no bytes. Results contained the stable Timer stage, delivery ID and private log. |
| Guard and stale bindings | Unknown pane refused. A preexisting unsent draft caused Timer exit 4 with no further receiver bytes. A replacement process in the same target pane caused shim exit 10. A stale simulated event also exited 10 before any input. |
| Watcher and asynchronous command | Actual installed `watch-codex` read fixture rollouts in an isolated tree. At 4%, and with a low five-hour reading, no action. At exactly 3%, one command finished and the isolated receiver got the document once. Further lower samples and a watcher restart did not duplicate it. A new reset opened another period and a 4%→2% jump delivered once. Removing the target produced command failure with exit 10. |
| Independent Pushover lane | In the watcher run, missing provider credentials produced `delivery_unconfirmed` while the real detached command succeeded and typed into only the test pane. In the reverse case, the actual command worker recorded failure from a missing binding and the same Notify Pushover worker recorded `accepted` with its transport mocked. No real provider traffic occurred. |

The receiver tests establish terminal injection and submission bytes. They do not establish real Codex receipt, steering, or checkpoint behavior.

## Stage C — live refusal before paste

The intended session was `agent-auto-stop:0.0`, pane `%11`, socket `/tmp/tmux-1000/default`, foreground Codex PID 2772207. Target identification agreed with the launch environment. Multiple active-turn observations returned `input_state: absent`. Temporarily resizing the designated window to 110×45 did not recover the guarded composer. At that size the alternate screen showed a prompt glyph on the live cursor row, with zero horizontal-rule rows under Timer's own predicate. The preceding discovery also observed a dim placeholder in the borderless layout at 58×26. The original inherited `latest` sizing policy was restored after each check.

At 21:38:05 CST on December 8 (03:38:05 UTC December 9), ran one explicit manual shim test while legitimate work was in progress. The document requested acknowledgment of the harmless marker `AAS-C-DEC08-94E2` and continuation. Delivery ID `now-4358af5f3b47` produced the following evidence in disposable state:

```text
IMMEDIATE_DELIVERY_STARTED: now-4358af5f3b47
TARGET_VERIFIED: agent-auto-stop:0.0 Codex PID 2772207 mode steer
UNSAFE_INPUT_STATE: before paste: no agent input box is visible (a menu, dialog, or unrecognized screen may be open).
ABORTED: Refusing to deliver: no agent input box is visible (a menu, dialog, or unrecognized screen may be open).
```

The shim preserved Timer's exit 4. The test exercised the manual entry point, identity binding and live refusal. Agent Notify did not initiate this test. Timer issued no paste or key, so there was no tmux input, Codex acknowledgment, or remote checkpoint. Idle, approval, compaction and transition behavior in this target remain unverified. No bypass was attempted.

### Actionable handoff for Agent Timer

The observed screen is consistent with a normal, borderless Codex composer in this active session. The guard's refusal is expected from its implementation. Larger dimensions alone did not resolve it. Evidence is insufficient to decide whether a supported Codex setting controls this rendering or whether some other supported idle layout would pass.

- [`input_state` and `is_rule`](/home/obtuse/git/agent-timer/agent-timer/agent-timer.py:388) require horizontal rules around the glyph. [`capture_screen`](/home/obtuse/git/agent-timer/agent-timer/agent-timer.py:428) already captures styled output, and `styled_chars` already extracts dim styling. Reproduce the renderer on a disposable Codex 0.174.0 pane with the same layout, capturing redacted empty, dim-placeholder, draft and multiline cases both active and idle.
- If the layout is supported, add a conservative alternate composer recognizer to the same input-state interface. Use positive evidence from the actual fixtures, such as the styled composer region, placement and cursor metadata from tmux `display-message -p`. A glyph or alternate-screen flag alone is insufficient. Require separate evidence for empty before paste and recognizable draft before the key. Preserve [`deliver_to_pane`](/home/obtuse/git/agent-timer/agent-timer/agent-timer.py:646)'s current guard, identity checks, and no-key refusal when ambiguous. Add negative menu, approval, review/compaction, clipped viewport and concurrent screen-transition fixtures. If safe positive evidence is unavailable, preserve the refusal and leave that layout unqualified.
- If atomic comparison to a manually armed process identity becomes a requirement, consider an optional identity precondition in [`cmd_send`](/home/obtuse/git/agent-timer/agent-timer/agent-timer.py:971) resolved through [`resolve_target`](/home/obtuse/git/agent-timer/agent-timer/agent-timer.py:321) and enforced by [`verify_target`](/home/obtuse/git/agent-timer/agent-timer/agent-timer.py:340) within the existing delivery checks. Today the shim rejects changed boot/server/pane/process identity at preflight and Timer pins what it resolves for delivery. The narrow gap between those invocations and same-process thread changes remain limitations. Operator disarming before retargeting is required. No broad Codex mode detector is needed in the shim.

No upstream changes were made under the assignment amendment.

## Stage D — pending

The inspected weekly cache was 19% remaining in one pool and flagged stale at 2,285 seconds old. The later direct account read and target rollout agreed at 17%; the [allowance investigation](ALLOWANCE.md) reproduced why Notify discarded that newer weekly value. A temporary production-watcher rule was not armed. Neither that reading nor the live screen supported a meaningful acknowledgment test. No test threshold was crossed or forced. Notify reported zero configured usage rules, zero blocking rules and zero usage action outcomes after qualification. No temporary entries needed cleanup.

## Checkpoint format and deployment decision

The full finalized instruction is [stop-and-compact.md](stop-and-compact.md). Its data path was validated with the isolated receiver and a comparable-size document. Live checkpoint generation through tmux depends on passing Stage C. A manual rehearsal at handoff separately exercises writing a usable, private checkpoint in the real workspace. It cannot stand in for live receipt, checkpoint timing at low allowance, or obedience to the stop instruction after steering.

The [production example](notify-rule.example.json) remains at the requested **3% remaining**. Evidence does not establish a safe operating margin. The watcher scans roughly every two seconds after each scan, but observes upstream rollout updates only. Cache age and repeated values matter more than the scan interval. Whole-percent observations, other sessions sharing the same account, a blind interval until a new rollout, Timer's two-second dwell, and Codex's tool or turn boundary can use up that margin before the first write. The guard failure must be resolved before any percentage is suitable for deployment. After guard qualification, if natural observations or rehearsal show material jumps or delay, test a higher provisional margin such as 10% with explicit approval. It is a starting point for measurement, not a validated safe percentage.

Next, qualify the existing guard with a supported normal layout or have Agent Timer's maintainer deliver and verify the narrow recognizer change. Resolve and verify Notify’s weekly reset handling as a separate prerequisite. Repeat the harmless live test, then verify actual checkpoint generation before arming production. The [README](README.md) gives the exact bind, enable, inspect, disable and retarget procedure.
