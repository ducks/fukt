# Capability matrix

Generated from inventory/capabilities.json. Each owner names a project evidence map in [the inventory](../inventory/projects.json). See [method](existing-ecosystem.md).

|Capability|Status|Evidence owners|Finding and recommendation|
|---|---|---|---|
|Project registration|PARTIAL|[getmoist.dev](source-index.md#getmoistdev)|Catalogue IDs resolve URLs but omit permitted revisions and operations. Maintain an operator allowlist separately.|
|Task specification|EXISTING|[claux](source-index.md#claux), [arf](source-index.md#arf), [osmosis](source-index.md#osmosis)|Spec context and ContextBundle already carry acceptance and scope.|
|Task decomposition|COMPOSABLE|[arf](source-index.md#arf), [sdd](source-index.md#sdd)|Human orders scoped specs and attaches skill checks.|
|Dependency management|EXISTING|[arf](source-index.md#arf), [llm-mux](source-index.md#llm-mux)|Roadmap depends_on records ordering. Review runtime step mapping.|
|Scheduling|PARTIAL|[ollo](source-index.md#ollo), [pond-nix](source-index.md#pond-nix)|Timers and CI triggers lack demonstrated joint capacity control. Manual slot suffices.|
|Worker registration|PARTIAL|[hatchery](source-index.md#hatchery), [scrapyard](source-index.md#scrapyard), [pond-nix](source-index.md#pond-nix)|Reviewed intake and a CI agent exist. Require a separate current operator grant.|
|Hardware discovery|EXISTING|[hatchery](source-index.md#hatchery), [nixify](source-index.md#nixify), [replaybook-hardware-explorer](source-index.md#replaybook-hardware-explorer)|Report captures CPU, storage, NICs and accelerators. Prefer Hatchery over migration drafts.|
|Capability-based dispatch|MISSING|[hatchery](source-index.md#hatchery), [scrapyard](source-index.md#scrapyard), [ollo](source-index.md#ollo)|No inspected path matched current authorized workers to these requirements. Start with manual matching.|
|Model selection|DUPLICATED|[claux](source-index.md#claux), [llm-mux](source-index.md#llm-mux), [highinference](source-index.md#highinference)|Use the chosen runner's model ID and keep catalogue discovery advisory.|
|Provider routing|DUPLICATED|[claux](source-index.md#claux), [llm-mux](source-index.md#llm-mux), [replaybook](source-index.md#replaybook)|Select a single route per attempt to avoid nested retries and price ambiguity.|
|Agent execution|DUPLICATED|[claux](source-index.md#claux), [osmosis](source-index.md#osmosis), [replaybook](source-index.md#replaybook), [agents-of-empires](source-index.md#agents-of-empires)|Native one-shot, Codex worker and benchmark adapters already invoke agents.|
|Session persistence|DUPLICATED|[claux](source-index.md#claux), [osmosis](source-index.md#osmosis), [ollo](source-index.md#ollo)|Retain runner-owned archives and references without synchronizing stores.|
|Context management|EXISTING|[osmosis](source-index.md#osmosis)|ContextBundle distinguishes authorized objectives and reference material.|
|Repository isolation|PARTIAL|[ollo](source-index.md#ollo), [claux](source-index.md#claux)|Constrained Cargo sandbox exists. Require disposable containment for broader tasks.|
|Workspace provisioning|COMPOSABLE|[claux](source-index.md#claux), [virshle](source-index.md#virshle), [replaybook](source-index.md#replaybook), [pond-nix](source-index.md#pond-nix)|Operator can allocate a separate guest and pinned checkout. Cross-tool automation unproven.|
|Secret handling|PARTIAL|[pond-nix](source-index.md#pond-nix), [replaybook](source-index.md#replaybook)|Private env files exist but agent exposure is possible. Broker narrow credentials outside guests.|
|Network policy|PARTIAL|[ollo](source-index.md#ollo), [replaybook-infra](source-index.md#replaybook-infra)|Namespace separation is profile-specific. Verify egress denial for each guest.|
|Resource limits|PARTIAL|[ollo](source-index.md#ollo)|Worker cgroups need a delegated parent. Verify limits and process-tree teardown.|
|Cost accounting|PARTIAL|[claux](source-index.md#claux), [llm-mux](source-index.md#llm-mux), [roi](source-index.md#roi)|Nullable usage and run times need task linkage and billing reconciliation.|
|Runtime verification|EXISTING|[tributary](source-index.md#tributary), [berth](source-index.md#berth), [trickle](source-index.md#trickle)|PTY, fault and federation probes exercise behavior within their own conditions.|
|Test execution|EXISTING|[claux](source-index.md#claux), [berth](source-index.md#berth), [sdd](source-index.md#sdd)|Named Make targets wrap checks. Review recipes at the pinned revision.|
|Artifact collection|EXISTING|[osmosis](source-index.md#osmosis), [agents-of-empires](source-index.md#agents-of-empires)|Native artifact IDs and match digests exist.|
|Evidence preservation|PARTIAL|[claux](source-index.md#claux), [agents-of-empires](source-index.md#agents-of-empires), [osmosis](source-index.md#osmosis), [replaybook](source-index.md#replaybook)|Claux records attempts, fingerprints and check files. Link independent rerun and human decision outside the worker.|
|Review|COMPOSABLE|[claux](source-index.md#claux), [osmosis](source-index.md#osmosis), [arf](source-index.md#arf)|Human can compare a complete change list and artifact references to acceptance criteria.|
|Approval|PARTIAL|[ollo](source-index.md#ollo), [osmosis](source-index.md#osmosis)|Native decisions cover particular actions. Preserve distinct human release authority.|
|Release|DUPLICATED|[claux](source-index.md#claux), [sdd](source-index.md#sdd), [getmoist.dev](source-index.md#getmoistdev)|Release targets have incompatible side effects. Select local preparation by inspection.|
|Deployment|EXISTING|[pond-nix](source-index.md#pond-nix)|Explicit deploy scripts belong to operators. Exclude from agent grants.|
|Rollback|PARTIAL|[pond-nix](source-index.md#pond-nix), [trickle](source-index.md#trickle)|Service recovery and restore drills are specific to their data. Require rehearsals before deployment.|
|Observability|PARTIAL|[claux](source-index.md#claux), [llm-mux](source-index.md#llm-mux), [agents-of-empires](source-index.md#agents-of-empires)|Ledger and trajectories lack common attempt identity. Cross-reference native IDs.|
|Failure recovery|EXISTING|[claux](source-index.md#claux), [osmosis](source-index.md#osmosis), [ollo](source-index.md#ollo)|Reconciliation states preserve ambiguity. Keep retries operator-driven.|
|Institutional memory|COMPOSABLE|[arf](source-index.md#arf), [osmosis](source-index.md#osmosis), [sdd](source-index.md#sdd)|Persist decisions and open questions in reviewed plans and context.|
|Skill distribution|EXISTING|[skillz](source-index.md#skillz)|Installer selects source subtrees. Review content and pin revisions before copying.|
|Skill improvement|PARTIAL|[sdd](source-index.md#sdd), [skillz](source-index.md#skillz)|Add demonstrated failure controls to SDD and review skill changes before redistribution.|
|Research publishing|EXISTING|[moist-research](source-index.md#moist-research), [roi](source-index.md#roi)|Stage reviewed reports using the existing research site.|
|Design conformance|PARTIAL|[generalpurpose.design](source-index.md#generalpurposedesign), [getmoist.dev](source-index.md#getmoistdev), [specimen](source-index.md#specimen)|Site checks and captures support review. Fukt typography and licensing require human inspection.|
|Live worker availability|UNVERIFIED|[scrapyard-site](source-index.md#scrapyard-site), [hatchery](source-index.md#hatchery)|Published parts and sample reports have no live lease or readiness proof.|
|Energy accounting|UNVERIFIED|[hatchery](source-index.md#hatchery), [scrapyard](source-index.md#scrapyard), [noware](source-index.md#noware)|No calibrated per-attempt meter trace found. Do not infer consumption from PSU ratings.|
|Fukt-owned scheduler|NOT_REQUIRED|[ollo](source-index.md#ollo), [pond-nix](source-index.md#pond-nix)|One supervised task needs no queue service. Reconsider only after observed contention.|
