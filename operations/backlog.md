# Production queue

2026-12-31 22:17 UTC · Order 001 reconciliation. **No active or stale assignments, no approved engineering slots.** Pilot owners returned all four assignments. The [final pilot state](../research/operations/cycles/second-closed.txt) is historical. No release or review decision inferred from elapsed time.

## Work awaiting authorization

1. **M-cli · Majakka** · proposed, unassigned. Close the stdin coverage gap for the existing M review without amending the patch. Jake decides whether this check is needed. [Scope and individual grant request](next.md).
2. **L-test · llm-mux [#74](https://github.com/ducks/llm-mux/issues/74) and [#64](https://github.com/ducks/llm-mux/issues/64)** · planned, unassigned, held for [offline prerequisites](blocked.md). Avoid duplicating existing fixes. One filtered test run can check both issues. [Plan and grant request](next.md). Stop until approved.
3. **L-errors · [#75](https://github.com/ducks/llm-mux/issues/75)** · deferred, unassigned. At f56698b3, src/process.rs:171–174 tags stderr failures. The test at 290 covers successful capture. Invalid UTF-8 replacement at 324 is also distinct from an I/O error. The ticket assumes an existing stdout failure fixture that this module does not demonstrate. Ask the maintainer whether deterministic error injection is possible without production changes. A future B task would require a test-only fixture proving stderr tagging and unchanged stdout behavior. Effort unknown until a deterministic fixture is identified. Reject flaky pipe races and production refactoring.

[Human review](review.md) owns R, M, N, L #72 and security referral #25. [Blocked work](blocked.md) owns C and infrastructure dependencies. Do not redispatch these from the intake list. Remaining upstream issues stay upstream. No additional work selected.

## Single-writer ownership

Only the designated coordinator edits assignments. Before dispatch reread disk and verify the grant, capacity, exact revision and conflicting upstream or local owners. Claim by recording the task and repo, authorized objective and decision, pin, named session and verifier, state, next action, evidence location and UTC update here. Confirm the written reservation before starting. Renew at a meaningful checkpoint with new evidence and remaining allowance. Renewal cannot extend authorization.

On return preserve artifacts and explicitly transfer to a named verifier, then human review. Record releases and transfers with old and new owners, acknowledgement, timestamp and outstanding effects. Release only after confirming work stopped and evidence is durable. An expired grant, missed handback, vanished session or inconsistent state means **stale, still occupied**. Inspect process status, owner response, artifacts, current pin and side effects. Hold if uncertain. Require operator reconciliation before contested reassignment. Never interpret a quiet session as consent. Git records and local directories do not provide a distributed lock.
