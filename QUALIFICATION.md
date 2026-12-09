# Qualification on Obtuse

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
