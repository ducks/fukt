# Build versus adopt

Proposed effort for implementation / ongoing maintenance. L means existing commands or a checklist, M means maintained mappings or fixtures, H means privileged operations or distributed state. Deferred and rejected items show the burden of taking them on. Owner evidence is in the [matrix](capability-matrix.md).

|Capability|Choice|Effort|Reason|
|---|---|---|---|
|Project registration|Configure|L/L|Catalogue IDs resolve URLs but omit permitted revisions and operations. Maintain an operator allowlist separately.|
|Task specification|Reuse unchanged|L/L|Spec context and ContextBundle already carry acceptance and scope.|
|Task decomposition|Compose|L/L|Human orders scoped specs and attaches skill checks.|
|Dependency management|Reuse unchanged|L/L|Roadmap depends_on records ordering. Review runtime step mapping.|
|Scheduling|Defer|L/M|Timers and CI triggers lack demonstrated joint capacity control. Manual slot suffices.|
|Worker registration|Configure|L/M|Reviewed intake and a CI agent exist. Require a separate current operator grant.|
|Hardware discovery|Reuse unchanged|L/L|Report captures CPU, storage, NICs and accelerators. Prefer Hatchery over migration drafts.|
|Capability-based dispatch|Defer|H/H|No inspected path matched current authorized workers to these requirements. Start with manual matching.|
|Model selection|Configure|L/L|Use the chosen runner's model ID and keep catalogue discovery advisory.|
|Provider routing|Reuse unchanged|L/M|Select a single route per attempt to avoid nested retries and price ambiguity.|
|Agent execution|Reuse unchanged|L/M|Native one-shot, Codex worker and benchmark adapters already invoke agents.|
|Session persistence|Reuse unchanged|L/M|Retain runner-owned archives and references without synchronizing stores.|
|Context management|Reuse unchanged|L/L|ContextBundle distinguishes authorized objectives and reference material.|
|Repository isolation|Configure|M/H|Constrained Cargo sandbox exists. Require disposable containment for broader tasks.|
|Workspace provisioning|Compose|M/M|Operator can allocate a separate guest and pinned checkout. Cross-tool automation unproven.|
|Secret handling|Configure|M/H|Private env files exist but agent exposure is possible. Broker narrow credentials outside guests.|
|Network policy|Configure|M/H|Namespace separation is profile-specific. Verify egress denial for each guest.|
|Resource limits|Configure|M/M|Worker cgroups need a delegated parent. Verify limits and process-tree teardown.|
|Cost accounting|Adapt|M/M|Nullable usage and run times need task linkage and billing reconciliation.|
|Runtime verification|Reuse unchanged|L/M|PTY, fault and federation probes exercise behavior within their own conditions.|
|Test execution|Reuse unchanged|L/L|Named Make targets wrap checks. Review recipes at the pinned revision.|
|Artifact collection|Reuse unchanged|L/M|Native artifact IDs and match digests exist.|
|Evidence preservation|Compose|M/M|Claux records attempts, fingerprints and check files. Link independent rerun and human decision outside the worker.|
|Review|Compose|L/L|Human can compare a complete change list and artifact references to acceptance criteria.|
|Approval|Compose|L/M|Native decisions cover particular actions. Preserve distinct human release authority.|
|Release|Configure|L/M|Release targets have incompatible side effects. Select local preparation by inspection.|
|Deployment|Reuse unchanged|L/H|Explicit deploy scripts belong to operators. Exclude from agent grants.|
|Rollback|Defer|M/H|Service recovery and restore drills are specific to their data. Require rehearsals before deployment.|
|Observability|Compose|L/M|Ledger and trajectories lack common attempt identity. Cross-reference native IDs.|
|Failure recovery|Reuse unchanged|L/M|Reconciliation states preserve ambiguity. Keep retries operator-driven.|
|Institutional memory|Compose|L/L|Persist decisions and open questions in reviewed plans and context.|
|Skill distribution|Configure|L/M|Installer selects source subtrees. Review content and pin revisions before copying.|
|Skill improvement|Extend an existing project|M/M|Add demonstrated failure controls to SDD and review skill changes before redistribution.|
|Research publishing|Reuse unchanged|L/M|Stage reviewed reports using the existing research site.|
|Design conformance|Compose|L/M|Site checks and captures support review. Fukt typography and licensing require human inspection.|
|Live worker availability|Defer|M/M|Published parts and sample reports have no live lease or readiness proof.|
|Energy accounting|Defer|M/M|No calibrated per-attempt meter trace found. Do not infer consumption from PSU ratings.|
|Fukt-owned scheduler|Reject|H/H|One supervised task needs no queue service. Reconsider only after observed contention.|
