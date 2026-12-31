# Native interface reference

|Project and evidence|Format|Fields or behavior|Boundary|
|---|---|---|---|
|getmoist.dev `data/projects.json`|registry|slug, repositoryUrl, relatedProjects|descriptive only, compare canonical Git URL|
|arf `src/lib.rs`|TOML Spec and Step|schema_version, status, context.acceptance, tests, evidence, depends_on|map to reviewed context and retain non_goals|
|osmosis `crates/bridge-protocol/src/lib.rs`|ContextBundle and Session|objective, reference_material, decisions, artifacts, workspace_id, active_task|deny unknown fields, link externally|
|osmosis `crates/bridge-protocol/src/approvals.rs`|ReviewPrompt|request_key, native_session, native_turn, native_item, form|bind response to request only|
|osmosis `crates/bridge-adapter-codex/src/worker.rs`|Codex native worker|session lifecycle and event handling|mailbox is separate|
|claux `src/cli.rs`|one-shot CLI|CLAUX_CONFIG, -p, --output-format, --transcript, --protocol|redact transcripts before transfer|
|claux `src/api/provider.rs`|ProviderStream|ApiEvent, cancellation and stream idle timeout|do not equate stream end with acceptance|
|claux `src/cost.rs`|UsageSummary|rounds, tool_calls, token counters, cost_usd, cost_source|retain null and mixed|
|claux `src/session.rs`|session archive|ArchivedMessage, engine persistence|reference locally by scoped ID|
|llm-mux `src/config/workflow.rs`|TOML StepType|shell, query, apply, input, store|input is not release permission|
|llm-mux `src/run_ledger.rs`|SQLite LedgerRun|id, working_dir, status, steps, duration_ms|namespace local numeric IDs|
|llm-mux `src/backend_executor/claude_backend.rs`|Claude backend|POST Anthropic messages and parse response|generic CLI is separate, see cli_backend.rs|
|ollo `src/patch_check.rs`|CheckArgs|action_id, target, kind, base_action_id|bounded single-file checks|
|ollo `src/patch_verify.rs`|cargo_integration.v1|test, files, toolchain, registry, cgroup_parent|host paths must remain operator controlled|
|hatchery `src/inventory.rs`|Report JSON|schema_version, collected_at_unix, session_id, processors, network, storage|asset_id optional|
|scrapyard `src/hatchery.rs`|inventory inbox|1.0, UUID, max 60000 bytes, diagnostic bounds|review before accepting|
|replaybook `integrations/host/benchmark_manifest.py`|BenchmarkManifest|pack_id, scenarios, attempts, sha256|preserve manifest revision|
|replaybook `integrations/host/adapters/codex.sh`|shell to JSONL|CODEX_HOME, REPLAYBOOK_AGENT_PAYLOAD, REPLAYBOOK_TRANSCRIPT_FILE|exit 2 on invalid bundle|
|replaybook `integrations/host/run-claux.sh`|shell to native JSON|REPLAYBOOK_MODEL, REPLAYBOOK_RESULT_FILE, REPLAYBOOK_INSTRUCTION_FILE|mutates guest configuration|
|replaybook `integrations/host/classify-agent-exit.sh`|status and console|137 with OOM marker, 255 with reboot marker|ambiguous without corroboration|
|replaybook `skills/replaybook-add-harness/scripts/validate_result.py`|normalized JSON v1|harness, model, optional usage and outcome|shape check cannot certify work|
|replaybook-infra `001-nginx-502-host/scenario.toml`|scenario v1|preflight.steps, verify.steps, restart_services|HTTP precondition differs from recovery|
|agents-of-empires `crates/controller/src/provenance.rs`|MatchProvenance v1|source_revision, manifest_sha256, verifier_sha256|source revision optional, require explicit base for review|
|roi `crates/roi-core/src/event.rs`|normalized events|platform, identity and provenance|activity is distinct from billing|
|claux `.github/workflows/release.yml`|release workflow|Git tag and platform artifacts|separate release authorization|
|sdd `docs/evidence/foundation/worker-controls.json`|negative control evidence|fixture results|preserve failed controls|
|fapper `src/bin/hil.rs`|serial RPC|device selection, install and launch|explicit device grant|
|specimen `src/protocol.rs`|catalogue protocol|versioned render data|avoid bundling font binaries|
|claux `src/managed.rs`|claux task|--worktree, --acceptance, --model, events.jsonl, result.json|pin base and keep native artifacts|
|claux `src/managed/verification.rs`|TOML Plan|criteria, checks, repairs, fingerprint and per-check status|fingerprint invalidation is local|
|claux `src/tools/task_report.rs`|TaskReport|state, summary, question|advisory only|
|replaybook-hardware-explorer `src/community_artifact.rs`|Replaybook community v1|hardware, inference, scenario, evaluation|closed schema, separate worktree|
