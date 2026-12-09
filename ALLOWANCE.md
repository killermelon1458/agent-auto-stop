# Allowance monitoring on Obtuse

Historical read-only investigation of the earlier Agent Notify runtime on December 8, 2026 CST. The then-installed weekly meter missed newer valid observations. Agent Notify 5267083 subsequently reconciled reset timestamp jitter and added opt-in active reads. The [current qualification](QUALIFICATION.md) records verification against the updated runtime and the remaining 3% risks.

## Same account meter, different observation times

All times below are UTC on December 9. The operator gave the first reading at the time of their instruction. A precise screen timestamp was not supplied.

| Source | Time | Weekly remaining | Five-hour remaining |
| --- | --- | --- | --- |
| Operator's Codex status | Before comparison | 18% | 98% |
| Agent Notify cache | Read 03:39:44 | 19%, observed 03:00:19 and stale | 95%, observed 03:39:36 |
| Target's raw Codex rollout | 03:40:30.539 | 18% | 94% |
| Authenticated App Server RPC | 03:40:32.936 | 17% | 93% |
| Target's raw Codex rollout | 03:40:33.526 | 17% | 93% |
| Agent Notify cache | Read 03:40:50 | 19%, still the 03:00:19 record | 93%, observed 03:40:33 |

A later authenticated reading and the next passive record agreed within 0.6 seconds. The five-hour decline after the operator's observation is consistent with subsequent account usage. The non-simultaneous comparison cannot allocate consumption to this particular assignment or establish when each percentage first changed. The weekly cache was demonstrably behind both sources even though the rollout contained new data.

The direct `codex` bucket had 7% used in its 300-minute primary window and 83% used in its 10,080-minute secondary window. The remaining values are `100 - usedPercent`. Agent Notify reads the equivalent rollout `used_percent` and identifies the windows by duration rather than primary/secondary position. Both sources expose reset times in Unix seconds. Conversation context utilization is a separate thread/token measure. Notify uses `payload.rate_limits` inside the rollout event and ignores the token/context `info` for these rules. App Server has a separate thread token usage notification. Context compaction does not appear as quota usage in this calculation. [Codex account limits](https://learn.chatgpt.com/docs/app-server#6-rate-limits-chatgpt) · [Versioned token event handler](https://github.com/openai/codex/blob/rust-v0.174.0/codex-rs/app-server/src/bespoke_event_handling.rs#L1589-L1615) · [Notify rollout parser](/home/obtuse/git/agent-notify/agent_notify.py:973)

## Why the weekly cache stopped updating

Read-only SQLite inspection showed the same weekly scope retained reset `1797203102` (23:05:02 UTC on December 13), with both `1797203101` and `1797203102` in its reset history. The direct account read and newer rollout observations consistently reported `1797203101`, one second earlier. The five-hour window retained the same reset second across the sampled sources and updated normally.

In [`record_usage`](/home/obtuse/git/agent-notify/agent_notify.py:1064), an unseen exact reset second creates a new period and the preceding second becomes a retired reset. A later return to the earlier second exits before updating the snapshot or evaluating the rule. An isolated reproduction using the **installed** Notify function with synthetic observations `R → R+1 → R` and a final 97% used yielded zero actions at the 3% threshold and retained 19% remaining. No live usage state, rules or binaries were modified. The cause of the upstream one-second variation was not established.

**Agent Notify handoff.** Reconcile bounded reset timestamp variation before period rollover/retired-reset lookup. Keep the allowance snapshot and fired identity on the same canonical period when near-equivalent timestamps occur during one window. Define the tolerance from fixtures and observed jitter, with a true-reset path that can recover from a distorted stored value without replaying completed actions. Expose reset reconciliation and dropped samples in diagnostics. Regression cases should include the observed `R → R+1 → R` at a threshold, alternating seconds from two sources/sessions with one action per period, genuine scheduled and early resets, retired resets, and existing state already split by jitter. Use a targeted migration/reconciliation for split scopes, preserving existing action records and intended deduplication. Deleting the live database risks losing those records and refiring rules. Rerun the current watcher tests using fixture rollouts and validate cache age and agreement during normal traffic before enabling automatic checkpointing.

## App Server support and measured cost

The locally generated schema from Codex CLI **0.174.0** declares both `account/rateLimits/read` and `account/rateLimits/updated`. A dedicated `codex app-server --listen stdio://` process used the existing authenticated account for one read. It received only `initialize`, `initialized`, and `account/rateLimits/read`, then exited cleanly on EOF. No login, reset, thread, or model-turn request was sent. The versioned implementation reads account limits through the authenticated account backend. This operation initiates no model inference and is not expected to spend model allowance. It does make network requests. The normal work occurring around the sample prevents a controlled before-and-after allowance attribution experiment. [Official protocol](https://learn.chatgpt.com/docs/app-server#6-rate-limits-chatgpt) · [Versioned request handler](https://github.com/openai/codex/blob/rust-v0.174.0/codex-rs/app-server/src/request_processors/account_processor.rs#L1136)

| Cost | Single host sample |
| --- | --- |
| Process launch to initialize response | 0.211 s |
| Account RPC | 0.289 s, about 0.50 s total to first answer |
| CPU | 0.147 s user and 0.236 s system for children, including the small socket diagnostic, with a four-second listening window |
| Memory | About 106 MiB aggregate process-tree RSS after the reply, about 109 MiB reported peak child RSS |
| Local JSON-RPC | 219 bytes sent and 1,540 received, including handshake and incidental notifications |
| Network | Three open TCP connections captured after the reply showed about 10.8 kB sent and 24.7 kB received in aggregate. This includes startup/background traffic and the query and excludes any connection already closed. It is neither per-RPC traffic nor an overhead benchmark for a persistent process. |

The returned percentages were whole numbers for this sample. Response time establishes query recency, while the service's measurement time and maximum accounting delay were unavailable. The near-synchronous rollout agreement is evidence for this sample, with no accuracy guarantee at a threshold.

The four-second no-inference listen received account and remote-control status notifications but no `account/rateLimits/updated`. In the versioned Codex source, `handle_token_count_event` publishes that allowance update through the thread event path when a rate-limit snapshot is present. A separate idle App Server connection is therefore unqualified as an account-wide push feed for usage from other processes or resets. It can be opportunistic when a maintained client already receives relevant events. A fresh allowance read remains the demonstrated mechanism. [Versioned update path](https://github.com/openai/codex/blob/rust-v0.174.0/codex-rs/app-server/src/bespoke_event_handling.rs#L1589-L1615)

## Source and polling recommendation

Fix passive reset reconciliation first. It already obtains fresh percentages during legitimate work, including the 17%/93% record, and has essentially no extra network cost. Consider an on-demand `account/rateLimits/read` diagnostic or an opt-in corroborating refresh when an armed account's passive data is stale or near its trigger. Route both sources through one account/bucket/window/period deduplication path. Respect workspace/provider scope and decline to merge unverified account identities. Use the latest valid observation without assuming that a new receipt implies a newer backend measurement. A fully polled replacement would add backend dependency and periodic load and still might miss a fast crossing.

Start an optional refresh conservatively, for example once every 60–120 seconds when armed and passive weekly data goes stale or enters a low-allowance band. Use a slower or absent refresh when disarmed, one in-flight request per account, short timeouts, jittered backoff on errors or throttling, and no change to the existing passive scan interval. Measure real refresh delay and quota jumps during ordinary usage before shortening the interval or qualifying 3%. No tested interval makes a three-point buffer reliable.

For infrequent diagnostics, use a bounded one-shot stdio subprocess. If continued refresh is warranted, a single supervised stdio child while needed can amortize process and startup work while holding roughly the observed order of memory. It still needs request/reply deadlines, reconnection, idle shutdown and fresh reads. Reuse of HTTPS connections between reads was not measured. Do not attach to or take ownership of the live Codex session to fetch account usage.

**Agent Timer handoff.** Allowance collection stays in Agent Notify. The independent Timer task is recognizing the observed borderless active composer while preserving guarded delivery. The [qualification report](QUALIFICATION.md) records the reproducer and proposed tests. Neither upstream was changed.
