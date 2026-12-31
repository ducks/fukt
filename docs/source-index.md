# Source index

Local revisions identify inspected objects. Remote availability of those exact objects is unverified. For all paths and SHA-256 values see [projects.json](../inventory/projects.json).

## claux

`../claux` · `b0650b273b30b26b3d1c706bc1b9d8db9174aac4` · recent local commit 2026-12-28 · MIT

Terminal coding agent — route streams, gate tools, supervise experimental tasks, pin acceptance checks and invalidate stale evidence. CLI and MCP client · `claux task start, attach, wait` · TOML, .mcp.json → events.jsonl, result.json, report.json and usage.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|local Rust binary and model endpoint|Cargo and evals CI|permission grants alone cannot contain a host|use existing coordinator outputs as review baseline|

`src/cli.rs`, `src/api/provider.rs`, `src/api/anthropic.rs`, `src/api/openai_compat.rs`, `src/config.rs`, `src/session.rs`, `src/cost.rs`, `src/permission_gate.rs`, `src/command_sandbox.rs`, `.github/workflows/release.yml`, `Cargo.toml`, `Makefile`, `README.md`, `src/managed.rs`, `src/managed/verification.rs`, `src/managed/verification/discovery.rs`, `src/tools/task_report.rs`, `src/tools/managed_task.rs`, `tests/managed_tasks.rs`, `docs/structured-task-reports.md`

## llm-mux

`../llm-mux` · `f56698b3993c6faee369b3ecb2619277764a1175` · older local commit 2026-09-05 · MIT

Model workflows — validate steps, invoke Claude API or generic CLI and resume ledger. workflow CLI · `make test` · TOML and env expansion → SQLite, step outputs.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|local binary plus backend|Cargo|resuming cannot undo side effects|use for explicitly defined dependencies|

`src/config/workflow.rs`, `src/backend_executor/claude_backend.rs`, `src/backend_executor/http_backend.rs`, `src/run_ledger.rs`, `src/workflow/executor.rs`, `src/apply_and_verify/verification.rs`, `Cargo.toml`, `Makefile`, `README.md`, `src/backend_executor/cli_backend.rs`

## replaybook

`../replaybook` · `7fa02fc692345c3e6e9b2c150ea3a9fd5daf9dce` · recent local commit 2026-12-23 · MIT

Incident evaluation — stage Codex, validate results, record runs and process hosted work. host adapter and service · `make host-check` · scenario TOML and REPLAYBOOK_* → JSON result and JSONL events.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Rust, shell, disposable guests|Cargo and harness checks|guest privileges unsuitable on host|keep scenario grading here|

`integrations/host/run-claux.sh`, `integrations/host/benchmark_manifest.py`, `integrations/host/classify-agent-exit.sh`, `src/runner.rs`, `src/recorder.rs`, `services/replaybook-api/src/worker.rs`, `integrations/host/adapters/codex.sh`, `skills/replaybook-add-harness/scripts/validate_result.py`, `skills/replaybook-add-harness/references/contract.md`, `Cargo.toml`, `LICENSE`, `Makefile`, `README.md`

## replaybook-infra

`../replaybook-infra` · `2b4884ea328c596e944547211124b187c04c7802` · recent local commit 2026-10-15 · MIT

Stateful incident pack — define broken nginx, service restarts and HTTP checks. Replaybook pack · `make validate` · TOML and Nix → HTTP expectations.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Replaybook NixOS guest|preflight and recovery checks|oracle script repairs, independent checks grade|reuse durability probes|

`001-nginx-502-host/scenario.toml`, `001-nginx-502-host/oracle.sh`, `worker/nixos.nix`, `LICENSE`, `Makefile`, `README.md`

## replaybook-scenarios

`../replaybook-scenarios` · `f6581900849fae152a1d7c7c8da176b829c41735` · older local commit 2026-07-05 · unknown

Container incident fixtures — wire broken nginx and a reference fix. Compose scenario · `docker compose up (scenario directory with matching file)` · Compose YAML → meta.json.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Docker Compose|CI runs replaybook test per directory|older format|contrast VM fixtures|

`001-nginx-502/docker-compose.yml`, `001-nginx-502/meta.json`, `001-nginx-502/solve.sh`, `.github/workflows/test.yml`, `README.md`

## roi

`../roi` · `6582fe427d831daeebe53471df123ae358218b17` · recent local commit 2026-12-13 · MIT

Return on Inference — normalize activity and assemble reports. collector CLI and web · `make report` · TOML → events and reports.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Rust service and storage|make test|activity cannot attribute inference spend|join accepted outcomes by source reference|

`crates/roi-core/src/event.rs`, `crates/roi-analysis/src/collector.rs`, `crates/roi-analysis/src/report.rs`, `roi.example.toml`, `Cargo.toml`, `LICENSE`, `Makefile`, `README.md`

## moist-research

`../moist-research` · `ab2b5eb56ef7fb808c76685c6a1e8fc867e1465a` · recent local commit 2026-12-31 · MIT software only

Research publication — generate catalogue and project indexes. static pages · `make test-content` · content metadata → HTML and indexes.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Python, Node, static hosting|browser and link checks|publication requires review of data rights|publish redacted methods|

`scripts/catalog.py`, `scripts/projects.py`, `tests/browser.mjs`, `tests/check.py`, `LICENSE`, `Makefile`, `README.md`

## scrapyard

`../scrapyard` · `ee8bb8a938c007df29487032df5e1cf3c1d98e50` · recent local commit 2026-12-23 · MIT

Hardware accounting — validate and stage Hatchery reports for review. HTTP and MCP · `make test` · TOML → SQLite and JSON.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Rust web service|Cargo and smoke probe|observations age|source reviewed hardware facts|

`src/wire.rs`, `src/hatchery.rs`, `src/observations.rs`, `src/mcp.rs`, `scripts/smoke.py`, `Cargo.toml`, `LICENSE`, `Makefile`, `README.md`, `src/economics.rs`

## hatchery

`../hatchery` · `63d8a9ef49db24ac08ac0b852b3d2463371e3bff` · recent local commit 2026-12-23 · MIT

Machine diagnostics — collect hardware, serialize and redact reports. CLI and registration client · `make boot-test` · TOML and flags → inventory 1.0 JSON.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Linux binary or boot image|VM boot and integration scripts|no ongoing availability|refresh observations|

`src/main.rs`, `src/collect.rs`, `src/inventory.rs`, `src/export.rs`, `src/registration.rs`, `scripts/boot.py`, `examples/inspection.json`, `examples/tagged.json`, `docs/inventory.schema.json`, `Cargo.toml`, `LICENSE`, `Makefile`, `README.md`, `src/benchmark.rs`, `src/config.rs`

## pond-nix

`../pond-nix` · `6a8ce9dc5561f9450cf5952eb4b7dc023745387a` · recent local commit 2026-12-26 · unknown

VPS configuration — configure Woodpecker and service deployment. NixOS modules · `make test-ci` · Nix → service definitions and logs.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|NixOS and remote shell|CI checks and restore drill|deploy mutates infrastructure|reuse reviewed runner configuration|

`services/woodpecker.nix`, `services/ci-settings.nix`, `scripts/deploy.sh`, `scripts/restore-drill.sh`, `Makefile`, `README.md`

## sdd

`../sdd` · `5baa4a53e86f35a15f3e6f62816e4fb6307d48cb` · recent local commit 2026-12-27 · MIT

Engineering skill evaluation — package foundation checklist and evaluate worker controls. SKILL.md and checkers · `make controls` · skill frontmatter → JSON evidence.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Python and fixture toolchains|negative controls|instructions are advisory|reuse acceptance checklist|

`skills/codebase-foundation/SKILL.md`, `skills/codebase-foundation/verify/run.py`, `skills/reliable-worker/verify/run.py`, `docs/evidence/foundation/worker-controls.json`, `LICENSE`, `Makefile`, `README.md`

## berth

`../berth` · `b4afba86f7b4938e1186f3b099d32b65599c8aa6` · recent local commit 2026-12-30 · MIT

Local Freenet environments — build dependency graph and inject faults. CLI and schema · `make test-freenet` · berth.toml → schema JSON and snapshots.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|local Rust and Freenet|fixture and live runtime suites|live runtime prerequisite|model fault tests|

`src/graph.rs`, `src/fault.rs`, `src/snapshot.rs`, `berth.schema.json`, `AGENTS.md`, `Cargo.toml`, `LICENSE`, `Makefile`, `README.md`, `src/config.rs`

## tributary

`../tributary` · `5a2d8884208c93b56a69e2f5065e860c4c05e6be` · recent local commit 2026-12-30 · MIT OR Apache-2.0

River terminal client — render UI and drive terminal recovery. TUI · `make pty` · TOML → terminal screens and wire messages.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|local Rust and River|Python PTY and crash tests|fake transport cannot prove convergence|pair terminal and native probes|

`src/ui.rs`, `src/wire.rs`, `tests/terminal.py`, `tests/recovery.py`, `tests/native_faults.py`, `Cargo.toml`, `LICENSE-APACHE`, `LICENSE-MIT`, `Makefile`, `README.md`

## majakka

`../majakka` · `656500bb466fb5c6604c68aca0f1d76b66528d24` · recent local commit 2026-12-30 · MIT AND LGPL-3.0-only

Freenet directory — store snapshots and exercise follow flows. CLI and native transport · `make follow-smoke` · atlas.json and fixtures → directory snapshots.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Rust client and optional network|reader and Python tests|offline success limited to snapshot|use portable fixtures|

`src/store.rs`, `src/native.rs`, `scripts/follow.py`, `tests/reader.rs`, `Cargo.toml`, `LICENSE`, `Makefile`, `README.md`, `config/atlas.json`

## noware

`../noware` · `aa62f8afb3bc3b81de3da1a893d221e930ccc051` · recent local commit 2026-12-31 · MIT

Delivery cost experiments — run delivery studies and render results. Python harness · `make test` · study config → study reports.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|local Python and optional containers|study tests and baseline|startup costs exclude useful work|separate cold starts|

`harness/study.py`, `harness/container_lane.py`, `harness/report.py`, `tests/test_study.py`, `LICENSE`, `Makefile`, `README.md`

## yhteys

`../yhteys` · `a9426ffa2dda45ab9955d4e76de29105a87d4c1d` · recent local commit 2026-12-30 · MIT

Cross-site feeds — publish and deliver signed snapshots. CLI and feed transport · `make demo-peers` · yhteys.toml → signed snapshots.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Rust peers and optional Freenet|CLI and mock feed tests|mock delivery insufficient|use peer replay checks|

`src/publish.rs`, `src/delivery.rs`, `src/snapshot.rs`, `scripts/peers.py`, `tests/cli.rs`, `Cargo.toml`, `LICENSE`, `Makefile`, `README.md`, `src/config.rs`

## trickle

`../trickle` · `9e64f4a60ea59d70af939ec2704b8b6815529352` · recent local commit 2026-12-30 · AGPL-3.0-only

Single-account federation — process follows, recovery and rotation. daemon and admin CLI · `make interop` · TOML and TRICKLE_CONFIG → ActivityPub and SQLite.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Rust service|admin isolation and interop lab|network side effects|run private lab only|

`src/federation.rs`, `src/recovery.rs`, `tests/admin-isolation.sh`, `tests/interoperability/lab.py`, `Cargo.toml`, `LICENSE`, `Makefile`, `README.md`, `src/bin/trickled.rs`

## fapper

`../fapper` · `b7e4790b192cc7ae9bcd0c6a76531db9ec70d57e` · recent local commit 2026-12-31 · MIT OR Apache-2.0

Flipper application experiments — inspect packages and install via device RPC. simulator and serial CLI · `make hil` · Cargo and SDK settings → FAP and device responses.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|host Rust and physical Flipper|inspector tests and simulator parity|installation modifies device|gate device claims|

`scripts/check_fap.py`, `src/bin/hil.rs`, `scripts/test_inspector.py`, `Cargo.toml`, `LICENSE-APACHE`, `LICENSE-MIT`, `Makefile`, `README.md`

## unabridged

`../unabridged` · `f4ced92f6620c1b067e96e4bf3a771e70b6cb733` · recent local commit 2026-12-28 · unknown

Android audiobook playback — drive app through adb and inspect UI. Android app and smoke script · `make test` · Gradle properties → APK and UI hierarchy.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Android SDK and emulator or device|Gradle and adb smoke|smoke needs target|record device and fixture|

`tools/smoke.py`, `tools/fixture.py`, `app/build.gradle.kts`, `Makefile`, `README.md`

## generalpurpose.design

`../generalpurpose.design` · `dd9dafa0162ee4dfb9dd1a3ceaec920d7afe96ec` · recent local commit 2026-12-29 · unknown

Design catalogue — generate identity proofs and capture screens. static pages · `make screenshots` · Zola TOML → HTML and captures.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Zola, Python and browser|site and font tests|font rights separate|borrow review workflow|

`scripts/identity.py`, `scripts/proof.py`, `scripts/screens.cjs`, `scripts/test_site.py`, `Makefile`, `README.md`

## getmoist.dev

`../getmoist.dev` · `1b6d1715ad99ecd85b32dfe860cb744ddd884681` · recent local commit 2026-12-29 · unknown

Project registry and site — validate registry and build pages. static catalogue · `make test-browser` · brand and site TOML → projects JSON and HTML.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Zola and Node|registry and Playwright tests|listing grants no authority|reuse project URLs|

`data/projects.json`, `data/repository-inventory.json`, `scripts/registry.mjs`, `scripts/build.mjs`, `tests/browser/site.spec.mjs`, `brand.toml`, `flake.nix`, `Makefile`, `README.md`

## tuishot

`../tuishot` · `8d65d499d35d21906278d6293781db8131b490aa` · older local commit 2026-04-16 · MIT

Terminal snapshots — diff rendered buffers. Rust crate · `make test` · TOML → screen diffs and SVG.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Rust and Ratatui|Cargo|no live input proof|cheap visual regression|

`crates/tuishot/src/diff.rs`, `crates/tuishot/src/svg.rs`, `Cargo.toml`, `Makefile`, `README.md`

## osmosis

`../osmosis` · `536312e37e79e19208848bb9933011486415672a` · recent local commit 2026-12-23 · unknown

Agent handoff — validate context, persist tasks and process Codex events. bridge CLI and mailbox MCP · `bridge schema` · grants and adapter settings → JSONL, typed receipts and SQLite.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Rust, SQLite and native Codex for execution|adapter contract tests|mailbox access conveys no execution approval|carry task and review references|

`crates/bridge-protocol/src/lib.rs`, `crates/bridge-protocol/src/approvals.rs`, `crates/bridge-store/src/lib.rs`, `crates/bridge-adapter-codex/src/worker.rs`, `crates/bridge-adapter-codex/tests/cli_evidence.rs`, `Cargo.toml`, `Makefile`, `README.md`

## ollo

`../ollo` · `875e284ede66eead55cf82a30f1b56c9763c57c0` · recent local commit 2026-12-23 · MIT

Restartable agent runtime — schedule waits, check edits and verify staged Cargo patches. CLI and Claux gate · `ollo eval run --suite smoke` · capability grants and JSON arguments → SQLite action events and JSON.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Rust, Linux cgroups and seccomp for patch lane|scripted eval and Cargo tests|experimental constrained patch profile|evaluate before building any runtime|

`src/schedule.rs`, `src/store.rs`, `src/patch_check.rs`, `src/patch_verify.rs`, `src/patch_promote.rs`, `src/worker_cgroup.rs`, `src/claux_gate.rs`, `src/eval.rs`, `Cargo.toml`, `README.md`

## virshle

`../virshle` · `673402367eb777a6a073e3e1e2bb5c0f06cbc89c` · recent local commit 2026-12-21 · GPL-2.0 text

VM operations — dispatch VM and peer commands. CLI and REST client · `virshle --help` · node and VM templates → peer and VM state.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|libvirt environment|CLI tests|management access powerful|assess disposable guest provisioning|

`virshle_cli/src/lib.rs`, `virshle_cli/src/tests.rs`, `virshle/src/main.rs`, `Cargo.toml`, `LICENSE.md`, `README.md`

## model-fingerprint

`../model-fingerprint` · `023233d56393fb877a0cc5fc4eb4e5fc91db466f` · recent local commit 2026-11-04 · MIT

Endpoint comparison — probe capabilities and render comparisons. Python module · `make test` · pilot parameters → capability reports.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Python and model API|pilot tests|behavior cannot establish identity|flag drift by endpoint|

`model_fingerprint/capabilities.py`, `model_fingerprint/provider_pilot.py`, `tests/test_provider_pilot.py`, `LICENSE`, `Makefile`, `README.md`

## jakegoldsborough.com

`../jakegoldsborough.com` · `31c2c1ea33654c667a9ec065c38222c8be95180d` · recent local commit 2026-12-31 · unknown

Engineering blog — check generated site and publish rack plans. static HTML · `python3 scripts/check-site.py` · Zola TOML → Markdown and HTML.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Zola and Python|site checks|plans age|link dated decisions|

`scripts/check-site.py`, `content/blog/2026/enter-the-scrapyard.md`, `content/blog/2026/little-rack-hosting.md`, `.woodpecker.yml`, `README.md`

## skillz

`../skillz` · `1b537ef2ec95220e9b8a659bea49c5fddacc5581` · older local commit 2026-08-08 · MIT OR Apache-2.0

Agent skill distribution — select Git subdirectories and copy skills. CLI · `make test` · source spec and target → skill files.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Rust and Git|installer unit tests|source selection needs review|pin skill sources|

`src/install.rs`, `src/validate.rs`, `src/update.rs`, `Cargo.toml`, `Makefile`, `README.md`

## specimen

`../specimen` · `03573e3ef72f7f43cf4dc33d43620110345f19bd` · recent local commit 2026-12-26 · MIT software

Typeface catalogue — serve render requests and validate protocol. HTTP and client · `python3 clients/conformance.py --help` · TOML → rendered previews.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Linux Rust service|integration and notices tests|font licensing separate|compare permitted assets|

`src/protocol.rs`, `src/render.rs`, `clients/conformance.py`, `tests/notices.py`, `Cargo.toml`, `LICENSE`, `Makefile`, `README.md`

## highinference

`../highinference` · `3f95208bbf0a8d28f251234449bb02234c07e419` · recent local commit 2026-12-12 · MIT

Model discovery — ingest metadata and serve catalogue. web and import commands · `make validate` · registry inputs → model records.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Rust web service|registry tests|metadata cannot establish runtime support|seed candidate models|

`src/discovery.rs`, `src/ingestion.rs`, `tests/registry.rs`, `Cargo.toml`, `LICENSE`, `Makefile`, `README.md`

## scrapyard-site

`../scrapyard-site` · `41ea4fdd6508e6f35c315a1e98ed210526f038e7` · recent local commit 2026-12-19 · unknown, OFL notice for assets

Published hardware record — expose build states. static HTML · `none` · generated pages → parts lists.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|static hosting|manual public comparison|publication may drift|cross-check aliases|

`index.html`, `build-eider-0592019a52e6.html`, `build-urho-d550d71ee382.html`, `build-wigeon-20d655ac3ef6.html`, `build-shared-network-infrastructure-c45a99930a4a.html`

## benchmarkOS

`../benchmarkOS` · `uncommitted` · uncommitted · unknown

System evaluation prototype — validate patches and run mock guest scenarios. Python scripts · `make test` · scenario flags → JSON reports.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Python and NixOS guests|mock and firewall tests|uncommitted prototype|compare independent recovery criteria|

`Makefile`, `scripts/scenario.py`, `scripts/firewall_scenario.py`, `scripts/benchmarkos.py`, `tests/test_scenario.py`

## arf

`../arf` · `8dec9f6b204eabe61ed53e2d0b71810c425c22ad` · recent local commit 2026-12-10 · MIT

Planning documents — validate versioned specs and roadmap dependencies. CLI and Rust store · `arf init` · .arf directory → TOML.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|local Rust binary|make test|ready has no execution authority|reuse acceptance and risk fields|

`src/lib.rs`, `src/main.rs`, `templates/spec.arf`, `Cargo.toml`, `Makefile`, `README.md`

## agents-of-empires

`../agents-of-empires` · `f2a15372ad3e5af6453da73f0bac6135776c62b8` · recent local commit 2026-10-12 · MIT

Infrastructure agent arena — dispatch command adapters and fingerprint match inputs. controller CLI · `make test` · arena manifest → match provenance and trajectories.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Rust and SSH guests|controller and adapter tests|competition context differs from maintenance|reuse verifier digest pattern|

`crates/agent/src/protocol.rs`, `crates/agent/src/command.rs`, `crates/controller/src/provenance.rs`, `crates/controller/src/trajectory.rs`, `crates/agent/tests/command_adapter.rs`, `Cargo.toml`, `Makefile`, `README.md`

## nixify

`../nixify` · `9c82efc352c13ca8f1cdfa38845abe509ff9d2bb` · recent local commit 2026-12-09 · MIT

Migration inventory — capture hardware config and draft modules. Linux CLI · `cargo test` · host probes and flags → Nix text and inventory.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Linux, optional nixos-generate-config|Cargo tests|draft lacks boot proof|compare migration evidence only|

`src/inventory.rs`, `src/hardware.rs`, `src/draft.rs`, `Cargo.toml`, `LICENSE`, `README.md`

## claux-task-coordinator-spike

`../claux-task-coordinator-spike` · `4e94f700da94f50ce9bdd9a527d6e66c79b2ed7e` · recent local commit 2026-11-03 · MIT

Claux experimental worktree — queue follow-ups and restrict delegated tasks. task CLI and TUI · `make test` · Claux config → task records.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|local Rust agent|managed task tests|earlier spike, overlapping current checkout|compare task ownership before extending|

`src/managed.rs`, `src/tools/managed_task.rs`, `tests/managed_tasks.rs`, `docs/task-coordinator-spike.md`, `Cargo.toml`, `Makefile`, `README.md`

## replaybook-hardware-explorer

`../replaybook-hardware-explorer` · `4efeea67d34c9aed33298d2a963bfb4e6f28cf8a` · recent local commit 2026-12-25 · MIT

Replaybook hardware comparison worktree — validate closed community artifacts and expose hardware routes. community CLI and HTTP API · `make community-check` · community-config-v1 JSON → community-result-v1 JSON.

|Environment|Verification|Limit|Opportunity|
|---|---|---|---|
|Rust API and browser|Python schema parity and JS tests|separate worktree, contributor data is untrusted|preserve inference conditions without disclosing raw hardware IDs|

`Cargo.toml`, `LICENSE`, `README.md`, `Makefile`, `src/community_artifact.rs`, `src/community_cli.rs`, `services/replaybook-api/src/community.rs`, `schemas/community-result-v1.json`, `tests/fixtures/community/artifact.json`, `tests/test_community_schema.py`, `site/community/app.js`

## External source snapshots

- poteto/how · MIT · [skills/how/SKILL.md](https://github.com/poteto/how/blob/b1ef42969ea7a2bb50aa26c2480274828a0385e7/skills/how/SKILL.md)
- poteto/noodle · MIT · [loop/loop.go](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/loop.go), [.noodle.toml](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/.noodle.toml), [README.md](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/README.md), [loop/control_review.go](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/control_review.go)
- poteto/brainmaxxing · MIT · [.agents/skills/reflect/SKILL.md](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.agents/skills/reflect/SKILL.md), [.agents/skills/ruminate/scripts/extract-conversations.py](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.agents/skills/ruminate/scripts/extract-conversations.py)
- poteto/verification-skill-example · unknown · [.cursor/skills/verify-atlas/SKILL.md](https://github.com/poteto/verification-skill-example/blob/d5abe70d0d8c671672b6cef4069363f26c488feb/.cursor/skills/verify-atlas/SKILL.md), [README.md](https://github.com/poteto/verification-skill-example/blob/d5abe70d0d8c671672b6cef4069363f26c488feb/README.md)
- cursor/plugins · MIT (pstack only) · [pstack/skills/create-verification-skill/SKILL.md](https://github.com/cursor/plugins/blob/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack/skills/create-verification-skill/SKILL.md), [pstack/skills/maintain-verification-skill/SKILL.md](https://github.com/cursor/plugins/blob/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack/skills/maintain-verification-skill/SKILL.md), [pstack/LICENSE](https://github.com/cursor/plugins/blob/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack/LICENSE), [pstack/README.md](https://github.com/cursor/plugins/blob/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack/README.md), [pstack/skills/how/SKILL.md](https://github.com/cursor/plugins/blob/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack/skills/how/SKILL.md)
- strongdm/attractor · Apache-2.0 · [attractor-spec.md](https://github.com/strongdm/attractor/blob/fb57a55ed97372a27ac90102f436947e29f48426/attractor-spec.md)
- OpenHands/OpenHands · MIT · [src/api/cloud/sandbox-service.api.ts](https://github.com/OpenHands/OpenHands/blob/0451ea0a9d616bdd23297fc439e4b4eed999dc8a/src/api/cloud/sandbox-service.api.ts), [README.md](https://github.com/OpenHands/OpenHands/blob/0451ea0a9d616bdd23297fc439e4b4eed999dc8a/README.md), [LICENSE](https://github.com/OpenHands/OpenHands/blob/0451ea0a9d616bdd23297fc439e4b4eed999dc8a/LICENSE)
- SWE-agent/SWE-agent · MIT · [sweagent/agent/agents.py](https://github.com/SWE-agent/SWE-agent/blob/3ea751c087f32b16e039a2233dd6eefecef325d5/sweagent/agent/agents.py)
- actions/runner · MIT · [src/Runner.Worker/JobRunner.cs](https://github.com/actions/runner/blob/55f52e57985ab40b2bce0e5747564787525abaae/src/Runner.Worker/JobRunner.cs)
- buildkite/agent · MIT · [agent/job_runner.go](https://github.com/buildkite/agent/blob/53f9531218292c2c3dc04871d17be67e2aefe0ae/agent/job_runner.go)
- temporalio/temporal · MIT · [service/matching/matching_engine.go](https://github.com/temporalio/temporal/blob/3d5633b060526deb3c357ed5158a7518b1004c45/service/matching/matching_engine.go)
- dagger/dagger · Apache-2.0 · [core/container.go](https://github.com/dagger/dagger/blob/3e4384dbdf859162dba46e7f586c13bfa8134309/core/container.go)
- NixOS/nix · LGPL-2.1 · [src/libstore/build/derivation-builder-impl.cc](https://github.com/NixOS/nix/blob/a8821cc7346955970803086a9345e8d8bae0b0b2/src/libstore/build/derivation-builder-impl.cc)
- bazelbuild/bazel · Apache-2.0 · [src/main/java/com/google/devtools/build/lib/remote/RemoteSpawnRunner.java](https://github.com/bazelbuild/bazel/blob/0f4e2ea46c0a8bdfdcf02b4bb6f6f624c89e205e/src/main/java/com/google/devtools/build/lib/remote/RemoteSpawnRunner.java)
- buildbarn/bb-remote-execution · Apache-2.0 · [pkg/builder/local_build_executor.go](https://github.com/buildbarn/bb-remote-execution/blob/349ad1373da42775c61577871b7d4bd299e07a1a/pkg/builder/local_build_executor.go)
- SWE-bench/SWE-bench · MIT · [swebench/harness/run_evaluation.py](https://github.com/SWE-bench/SWE-bench/blob/02e7a74ffd0b707aab73d203fe87bdc7c76afc8e/swebench/harness/run_evaluation.py)
- itsmekeyan/open-factory · MIT · [plugins/pstack/hooks/session-start](https://github.com/itsmekeyan/open-factory/blob/0b44aaf311e15a24b6a19bd5449ff7b6579e155e/plugins/pstack/hooks/session-start)
