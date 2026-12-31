# Prior art · 2026-12-31

The [source index](source-index.md#external-source-snapshots) links directly
to the inspected files at **17 external commits**. [Retrieval records](../research/sources.json)
include hashes, repository owners, paths, licenses and dated web sources.
Source observations below concern the sampled implementations. Skills are
instructions. Vendor documentation describes intended behavior. Limitations
are visible in code or describe the limit of the evidence. No external
workload was run and no productivity outcome was independently reproduced.

## Lauren Tan's work

The API returned 404 for poteto/pstack and poteto/open-factory. That only
establishes visibility under those names at lookup. The following sources
were accessible.

|Source and relationship|Execution, state and verification|Authority, limits and transfer|
|---|---|---|
|[cursor/plugins, pstack](https://github.com/cursor/plugins/tree/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack) · MIT within this subtree, Lauren Tan copyright|Host agent follows create-verification-skill to inspect a repository, produce a local skill and feature map, then prove it. Maintenance compares mapped behaviors against source and a live session, proposing corrections.|Skills inherit host permissions and repository state. No hard containment or trusted approval follows from a prompt. Add a feature-to-probe map to SDD and require a witnessed rehearsal before accepting updates.|
|[poteto/verification-skill-example](https://github.com/poteto/verification-skill-example) · no license established|Atlas instructions describe launching, driving via CDP, capturing evidence and cleanup with per-feature references. The README labels the app fictional and omits the driver.|No runnable guarantee. A browser debug endpoint is privileged. Reuse the checklist idea with Moist's actual Playwright tests and operator-reviewed changes.|
|[poteto/noodle](https://github.com/poteto/noodle) · MIT, separate Go project|loop.go handles active sessions, merge queue, shutdown and canonical state flush. control_review.go checks a pending order before merge. .noodle.toml maps routes, skills and backlog scripts. [Setup](https://poteto.github.io/noodle/getting-started) calls for Git and an agent.|Worktrees separate edits only. The sampled Claude args skip permission prompts. A pending-review path does not guarantee universal human review. Compare Ollo and the Claux spike before adopting orchestration. Borrow explicit pending and interrupted states.|
|[poteto/brainmaxxing](https://github.com/poteto/brainmaxxing) · MIT|Reflect directs an agent to update indexed notes, skills or structural checks. A Python extractor batches Claude Code JSONL conversations. Files persist across sessions.|Requires access to sensitive histories. No demonstrated independent correctness gate. Keep ARF and Osmosis decisions curated, convert repeated failures to SDD controls, require human review and exclude raw history.|
|[poteto/how](https://github.com/poteto/how) · MIT|Standalone skill routes simple questions to direct explanation and complex ones through exploration and optional critique. pstack also contains a different How text with placement guidance.|Agent context and repository access suffice. Neither text enforces isolation or approval. Use a source walkthrough during investigation and validate conclusions against real calls. No shared runtime dependency established.|
|[itsmekeyan/open-factory](https://github.com/itsmekeyan/open-factory) · MIT third-party port|The project describes Claude Code and Codex portability. Inspected session-start hook prints a neighboring context file for host injection.|A hook runs with host rights. No equivalence test across harnesses observed. Prefer explicitly selected Skillz content over automatic context injection. Do not attribute ownership to Tan.|

The [Pocock interview transcript](https://mwolf.dev/library/live-poteto-creator-of-pstack-on-shipping-1-000-s-of-pr-s-a-month-at-spacex/live-poteto-creator-of-pstack-on-shipping-1-000-s-of-pr-s-a-month-at-spacex)
relates trust to investment in the environment. The public descriptions of the
[factory discussion](https://www.youtube.com/watch?v=7_kbBlaCQ9k) and
[engineering talk](https://www.youtube.com/watch?v=O_zcc6Xl12g) frame automation
around feedback and architecture. These are interview or talk materials,
not independent replications. The actionable hypothesis is to teach an agent
how to observe one behavior, test whether it notices a broken control, and
update the instructions only after demonstrated drift. Volume figures give
no evidence of acceptance cost or safety.

## Systems by decision

License labels apply to sampled repositories. Hosted services, models and
customer deployments require their own terms. Unless explicitly identified,
a native human approval requirement was not established. Fukt would always
keep a separate human gate. The final column is architectural judgment.

|System and evidence|Problem, execution and state|Verification, isolation and authority|Overlap and decision|
|---|---|---|---|
|[StrongDM](https://factory.strongdm.ai/) and strongdm/attractor · Apache-2.0 spec|Vendor describes noninteractive scenario-driven work and [service doubles](https://factory.strongdm.ai/techniques/dtu). Attractor specifies graph handlers, context and checkpoints. Inspected tree is specs and license.|External scenarios can expose behavior beyond visible tests. Twins must be maintained. No operational sandbox proven by a spec. Vendor's human-free review claim remains self-reported.|Replaybook and Trickle already model incidents and peers. Keep holdout cases outside editable scope. Build no twin platform.|
|OpenHands/OpenHands · MIT|At this pin README identifies Agent Canvas, a local or hosted agent front end with multiple backends and persisted local state. sandbox-service.api.ts looks up cloud sandboxes by ID.|The client explicitly requires a cloud backend for those calls. UI status cannot attest sandbox strength or operator consent. Backend, credentials and product tests remain necessary.|Osmosis already bridges services. Borrow explicit backend readiness, defer another control UI.|
|SWE-agent · MIT|Python agent loop with model, tools, environment, trajectory and configurable retries. agents.py handles blocked actions and malformed output.|Retry scoring and action filtering are distinct from an independent grader. Isolation depends on execution environment. No merge gate shown.|Compare Claux traces. Retain rejected actions and retry provenance.|
|SWE-bench/SWE-bench · MIT harness, dataset terms separate|Evaluation loads predictions and tests in Docker and stages patch assets. run_evaluation.py has a skip-patch control.|A separate test run can discriminate a fix. Container privileges and image cost vary. Test success carries no authorization.|Apply the negative control to Replaybook-style cohorts and pinned maintenance cases.|
|[Factory Droid](https://docs.factory.com/droid-exec/overview) · vendor documentation, closed service terms assumed pending review|Headless one-shot CLI accepts prompt files. [CLI reference](https://docs.factory.com/droid-cli/cli-reference) describes JSON streams and permission flags. Client installation and a configured provider are required.|Structured output is useful for collectors. Permission bypass exists. Storage guarantees, isolation and independent grading unverified.|Compare Claux one-shot and Osmosis events. Preserve exit and stream separately. No reason to require another vendor.|
|actions/runner · MIT runner|JobRunner.cs consumes service requests and runs steps with cancellation. Workflows extend via actions. Logs and status depend on GitHub.|Exit status and configured [environment reviewers](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) cover different scopes. Self-hosted machines can retain state.|Claux release workflow uses tags. Reuse repository CI with explicit protected release steps.|
|buildkite/agent · MIT agent|Self-hosted job runner constructs environments, consumes service jobs and supports hooks. [Pipeline glossary](https://buildkite.com/docs/pipelines/glossary) describes queues and block steps.|Signature failure can warn or block in job_runner.go. A block can be lifted via API. Host isolation and approver identity depend on operator policy.|Compare pond-nix Woodpecker. Borrow fail-closed verification behavior and queue labels, avoid a second fleet.|
|temporalio/temporal · MIT|Matching service tracks worker polling. Workers execute workflow and activity code against a durable [event history](https://docs.temporal.io/encyclopedia/event-history). Requires service and persistence.|Replay reconstructs decisions. External effects still require reconciliation. Worker isolation and approval signals are application responsibilities.|Ollo and Osmosis already model uncertain outcomes. Adopt the reconciliation discipline, defer a durable service.|
|dagger/dagger · Apache-2.0|Container objects, mounted files and typed operations compose builds through an engine. [Engine cache](https://devel.docs.dagger.io/reference/glossary/) may be absent.|Run tests inside configured containers. Mounts and engine access widen trust. Approval belongs to caller. Cache reuse cannot demonstrate a clean rerun.|Make and Nix cover current checks. Consider modules only for measured CI drift.|
|NixOS/nix · LGPL-2.1 per API|Derivation builder registers outputs and references in a store. Expressions extend builds. [Remote builders](https://nix.dev/tutorials/nixos/distributed-builds-setup.html) require explicit trust and transport setup.|Build checks and sandbox settings depend on derivation and host. Build success cannot verify device interaction. Operator grants builder access.|Reuse Moist flake pins and local checks. Keep remote building disabled here.|
|bazelbuild/bazel · Apache-2.0|RemoteSpawnRunner consults action cache and dispatches remote execution. Requires build rules and a compatible service.|Code treats nonzero hits or missing mandatory outputs as misses. Tests are actions. Remote isolation and approvals belong to service and caller.|Borrow completeness checks for evidence. Migrating existing Cargo projects adds maintenance without observed demand.|
|buildbarn/bb-remote-execution · Apache-2.0|LocalBuildExecutor reads commands, prepares build directories, checks readiness and uploads blobs. Requires compatible scheduling, storage and runner services.|Action output and readiness are machine signals. Build directory separation alone cannot certify safe multi-tenancy. No human release gate in the executor.|Use this as a reference for readiness versus identity if distributed build demand emerges. Defer remote agent scheduling.|

The recurring useful split is between **performing an action**, **observing
its effects** and **authorizing the next action**. None of the inspected
interfaces establishes all three for an arbitrary Moist project.
