# Interfaces before contracts

The [32 native surfaces](native-interfaces.md) link to specific files. They
cover task and session schemas, model and provider boundaries, worker facts,
results, logs, artifacts, approval prompts and release triggers. The following
mappings are design proposals based on those definitions.

|From → to|What fits|What must stay distinct|
|---|---|---|
|Moist registry → ARF project directory|repositoryUrl can identify an origin|a listing omits revision, grant and allowed operations|
|ARF Spec → Osmosis ContextBundle|what to objective after operator confirmation, acceptance to acceptance_criteria, risks and non-goals to constraints, open_questions directly|ARF Step.depends_on belongs in the roadmap. Do not add unknown fields to strict Rust structs.|
|Osmosis TaskReceipt → native run|task and session IDs link one attempt|OutcomeUnknown requires reconciliation. Complete can carry changes_complete=false.|
|Claux → Replaybook|run-claux.sh already translates native JSON and retains partial usage after interruption|the adapter initializes config and bypasses tool permission prompts inside evaluation. Never run it as a host wrapper.|
|Codex → Replaybook or Osmosis|JSONL and native sessions both preserve detail|Replaybook stages a disposable payload. Osmosis tracks native review identity. Transcripts are sensitive.|
|llm-mux → provider|WorkflowConfig describes query and apply separately. HTTP backend treats command as a URL.|ClaudeBackend posts to Anthropic messages. CliBackend has a claude command fixture. Live Claude Code integration was not exercised.|
|Hatchery → Scrapyard|inventory 1.0, session UUID, private review queue|wire.rs pins an earlier schema and denies unknown fields. Check limits and drift before import. A report conveys no lease.|
|Agents of Empires → review|MatchProvenance separates verifier and manifest digests|optional source revision is too weak for promotion.|
|Replaybook → ROI|model, timings and observed costs can accompany outcomes|normalization validates types. ROI event provenance does not prove cost or causality.|

Replaybook's adapter contract calls the transcript optional, yet codex.sh
requires a transcript path. validate_result.py permits an absent usage object
and does not demand a passing scenario. A generic validator alone cannot prove
a real run. The host classifier corroborates exit codes with console evidence.
Keep raw status, signal, timeout, classifier and checks separately.

## Minimal proposed contract

One **review record** links existing files. This is a paper design for a manual
trial. No schema, wire transport, writable API or new ID service is needed in M0.

|Property|Decision|
|---|---|
|Producer and consumers|Operator assembles, independent verifier supplies observations, human reviewer decides. Research consumes only redacted export.|
|Required identity|Record version, canonical origin and base commit, spec digest, criteria IDs, operator grant reference, bounds on paths, budget, environment and expiry.|
|Required attempt data|Local sequence and native owner/ID, provider and model or explicit none, tool versions, environment digest, timestamps, terminal or unknown state, patch digest or explicit absence, usage source and coverage.|
|Required evidence|Per criterion, required observation, status including missing, verifier identity, command and exit or reason absent, artifact digest and location. Decision starts pending. A decision requires actor, time, scope, subject digest and rationale.|
|Optional|Parent attempt, redacted transcript, hardware observation, billing reference, open questions and follow-up spec.|
|Versioning and migration|Start with a dated template. Reject unfamiliar major versions. Allow optional additions only outside native objects. Link existing IDs as owner plus ID, preserve originals and leave absent fields unknown. No backfill of success.|
|Validation|Second operator checks allowlist, fresh base, scope, bounds and native format, recomputes digests and checks coverage. Authenticate the decision separately against the exact review subject.|
|Failure|Missing evidence blocks the affected criterion. A mismatch, expired grant, incomplete change set or ambiguous effect freezes progression. Preserve all attempts. A revision requires new review.|
|Trust|Agent may supply a patch and claims only. Worker cannot authorize itself. Reviewer reads independently stored bytes. The record references authority and cannot grant it.|

Project remains a Git identity plus operator eligibility. Task stays in ARF
or an existing bundle. Worker and capability stay as time-bounded observations.
Execution, evidence and result are references grouped per attempt. Approval
remains an independently authenticated human action. Drop the review record
if native artifacts already answer the same questions in a handoff trial.

## Most consequential overlap · managed Claux tasks

At the primary Claux pin, src/managed.rs exposes start, attach, wait, send,
resume, retry, recover and cancel. The earlier spike is historical evidence.
The primary start options include a worktree, pinned model, timeout and either
a selected acceptance file or automatic discovery. Discovery prefers make check
over make test. A fixed command name still executes repository-controlled recipes.

src/managed/verification.rs reads up to 16 KiB of TOML with 1–16 criteria,
1–8 checks and zero to two repairs. It records command, status, exit_code and
artifact for each attempted check, stops on failure and rechecks a worktree
fingerprint. tests/managed_tasks.rs includes permission and stale-edit cases.
src/tools/task_report.rs rejects additional fields. A model can request
ready_for_review but cannot inject a passing verification flag.

Read report.json as advisory, events.jsonl as chronology, and result.json
verification as coordinator evidence. Preserve check JSON files as well.
A changed fingerprint may invalidate prior success. A missing diff is possible.
Check the current base and independently reconstruct the patch. The coordinator
shares the working environment, so independent repetition remains a separate
claim. Test this native package before creating any template.
