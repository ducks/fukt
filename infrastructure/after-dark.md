# Fukt After Dark · Order 001 readiness

**Disabled.** No shift, host or unattended provider is approved. B1 applies only to supervised work. A prepared queue grants no rights. No timer or service was configured.

## First unattended queue proposed to Jake

One entry only, [M-cli](../operations/next.md) at ducks/majakka `656500bb466fb5c6604c68aca0f1d76b66528d24`, candidate SHA-256 `4d8a35da9d01ab3d719a90ad6be6982a596095f63fdf2c11dc3db91d23091f9b`. Use only if still needed, preapproved, unclaimed and **not already run in the supervised shift**. Otherwise cancel with an empty queue. No discovery, fallback jobs, changes to the diff or retries.

Proposed configuration for a future single operator launch on an approved local Linux x86-64 runner. Two sequential independent fresh sessions, one work pass and one verifier pass from original criteria. Five minutes each including setup, twelve minutes hard expiry from launch including shutdown. One CPU, 1 GiB RAM, 128 MiB scratch per role, one active role. No build, no remote worker, no inherited credentials, no external network, no purchases, zero additional billed calls. Only an approved offline agent configuration with enforced maximum 16,000 total inference tokens per role, including context and output, qualifies. No such endpoint or budget enforcement is verified. If unavailable, do not launch. A human-supervised offline command rehearsal without inference can check mechanics separately.

Simplest proposed mechanism is a manually started, transient local systemd scope or one-shot unit with enforced resource and process-group limits, existing agent CLI and reviewed shell commands for the Python cases. Require a tested runtime deadline for the entire unit and a second outer stop if it hangs. No persistent scheduling. A Make target or Nix environment can supply reproducible tools, neither establishes independence. Existing CI would need distinct runner and credential approval. Cron only triggers work. SSH and worktrees attached to sibling repositories remain excluded.

## Go or hold checklist

- [x] Bounded input, explicit oracle and existing candidate preserved. [Prior operations](../research/operations/findings.md) demonstrated separate supervised sessions, archives and human review routing.
- [x] Local command availability checked in [inventory](inventory.md). Claux 4eeb568b src/managed.rs has worktree and timeout options and cooperative cancellation. src/managed/verification.rs checks fingerprints. No installed Claux CLI or guaranteed descendant termination demonstrated.
- [ ] Jake signs the precise queue, host, time window, session identities, model, limits, evidence location, escalation contact and stop authority. Recheck the candidate and pin immediately before use.
- [ ] Demonstrate a single exclusive claim, no concurrent launch, one attempt per role, no agent or provider retries and no queue mutation. A Markdown reservation requires cooperation.
- [ ] Demonstrate read-only original inputs, two separate restricted scratch roots, no credentials or egress and no cross-role writes. Validate bwrap or equivalent confinement. Git archives alone cannot enforce this.
- [ ] Prove time, CPU, memory, disk and token cutoffs, safe operator cancellation and descendant cleanup under interruption. timeout alone is insufficient. Verify delegated controls before trusting systemd limits.
- [ ] Verify separate trusted outputs, preserved patch bytes and logs across runner loss. The verifier must obtain the pin, original criteria and diff independently of the investigator's claims.
- [ ] Rehearse failure, stale claim reconciliation and shutdown. On any missing evidence or policy exception halt the entire queue, retain partial artifacts, leave uncertain ownership held for human inspection and never automatically reclaim.
- [ ] Demonstrate no running children, remaining triggers or repeated dispatch after exit. Produce a local [morning report](../playbooks/reporting.md) listing attempts, limits, costs, outcomes, missing proof, skipped work and owner decisions. Await Jake. No integration or publication.
