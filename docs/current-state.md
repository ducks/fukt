# How work moves today

Reconstruction from ARF templates, SDD, Berth AGENTS.md, product Makefiles,
Claux and Osmosis sources, and release recipes. The sequence is the brief's
hypothesis. The individual tools are observable, their consistent use together
is unverified. “Assisted” means a human chooses whether to invoke it.

|Stage|Available automation|Human decision and likely loss|Proposed retention|
|---|---|---|---|
|Investigate|Moist registry and Git history|Which revision matters? Dirty changes disappear on handoff.|Record commit plus separate hashes.|
|Establish prior art|Research indexes|Assess originality and licensing. URLs drift.|Pin sources and retrieval dates.|
|Define milestone|ARF Spec and Roadmap|Choose one outcome and non-goals. Chat intent gets compressed.|Link immutable spec.|
|Set acceptance|SpecContext and product instructions|Choose decisive observations. Commands alone lose intent.|Map criterion to negative control.|
|Select environment|Hatchery report and Nix shell|Check readiness and authorization. Inventory ages.|Date the grant and capability proof.|
|Dispatch|Claux managed task or Osmosis Codex worker|Select provider, scope and budget. Session IDs are local.|Save native ID with owner.|
|Implement|Harness tools, experimental Ollo edit|Bound writable paths. A changed base invalidates review.|Retain base and patch digest.|
|Verify|Make, PTY, browser and scenario checks|Choose realistic conditions. A skipped probe can look green.|Record required versus observed checks.|
|Collect|Replaybook recording and Osmosis artifacts|Redact sensitive traces. Failure paths lose cost.|Keep attempt ledger even on cancellation.|
|Review|Native review prompts and diff|Judge sufficiency and regressions. Summaries omit context.|Independent reviewer reads raw evidence.|
|Decide|Ollo action approvals|Accept, reject or revise. A tool approval has narrow scope.|Bind decision to exact action and bytes.|
|Release|Tag workflows and deployment scripts|Authorize separately. A Make target may push.|Record release identity and rollback owner.|
|Learn|SDD controls and Skillz installation|Confirm a repeatable failure. Anecdotes become rules.|Review a test and versioned skill diff.|

On resumption, read the pinned objective, constraints, prior decisions, outstanding
questions and last known state through Osmosis ContextBundle or the reviewed
spec. Check the actual base and any incomplete effects before retrying. A
reference document cannot amend the objective.
