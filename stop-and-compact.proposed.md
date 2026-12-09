# Stop work and save a checkpoint

Pause the current assignment now. Stop starting new work. Save a handoff immediately using what you already know. If an operation needs prompt attention to prevent damage or leave state consistent, do the minimum needed and record its status. Leave other operations alone if interrupting them could cause harm.

Use the assignment's established checkpoint location if it is writable and you can create a new file there. Otherwise use a private, authorized writable location. Name the file `checkpoint-<assignment-slug>-<UTC-YYYYMMDDTHHMMSSZ>-<unique-suffix>.md`. Create it exclusively or use a new uniquely named directory. Keep existing checkpoints. If the normal workspace location is read-only and no private writable checkpoint location exists, use a unique file in the authorized workspace with private permissions and leave it untracked.

**Write the first usable version to disk now.** Record the assignment and intended end state, key requirements and authorization limits, current repository or workspace, last verified result, any in-flight operation or blocker, and the exact next safe action. Mark an unknown as unknown. Use available context and avoid waiting for a full inventory.

If allowance permits, expand the saved checkpoint in place with:

- The original assignment, acceptance criteria, explicit approvals and constraints, and governing project instructions or documentation with paths and authority.
- Repository and worktree paths, branches, known commits and verified dirty or untracked state. List changed files and explain uncommitted work. Identify relevant artifacts or logs by path.
- Work completed, current implementation state, and decisions with their reasons.
- Tests actually run and their outcomes, including failures, skipped tests and outstanding verification.
- Blockers, unresolved decisions, and in-flight processes or operations with any known IDs, paths, status and safe follow-up. Preserve other agents' changes.
- Remaining work in execution order, the exact recommended first action, and any actions requiring explicit authorization.

Separate verified facts from assumptions and unverified work. Exclude secrets, credentials and raw sensitive payloads. Keep the checkpoint local. Existing assignment authorizations and project policies still apply. A checkpoint request grants no new permission for commits, pushes, publication, deployment, reverts or other state changes. Skip optional investigation, tests, refactoring and cleanup.

Leave the minimal checkpoint intact if you cannot expand it safely. Report the checkpoint path and any important in-flight operation, then end your turn. Wait for a new explicit instruction before resuming the original assignment.
