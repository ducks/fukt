# Factory archaeology

On 2026-12-31 the audit screened sibling directories, the [216 names returned by GitHub](../evidence/github.txt),
the getmoist.dev project and repository JSON registries, the published
[Moist](https://getmoist.dev/), [design](https://generalpurpose.design/) and
[Scrapyard](https://scrapyard.getmoist.dev/) sites and the engineering blog.
The older registry describes a 165-repository crawl. Visibility, filters and
dates differ. The [probe](../evidence/probe.txt) matched just 12 of 34 distinct
audited Git URLs against exact project repositoryUrl values. This measures
primary URL coverage only. Aliases, related links and local branches can differ.

The [source index](source-index.md) and [project records](../inventory/projects.json)
are the evidence key throughout this dossier. A project name refers to that
record's paths at its local revision. Each digest covers the raw blob. Recent
means the latest local commit dates from October 2026 onwards. Older indicates
less recent local evidence. Neither establishes upstream support. License
labels reflect local notices or manifests. Unknown means no clear grant
established in the inspected scope. CLI and test examples describe surfaces,
never a recommendation to run them unsupervised.

## Selection and confidence

Sampled 37 records covering 34 distinct committed repositories, second
Claux and Replaybook revisions, and one uncommitted prototype. Included production tools,
their adapters, evaluation controls, infrastructure and contrasting product
surfaces. Excluded unrelated apps, historical forks, repeated worktrees and
publication mirrors unless they changed a conclusion. Discovery names alone
carry no capability credit. This is a targeted audit, not coverage of every branch.

- **Implemented** means a concrete source path exists. Code inspection is weaker than a successful run. Static catalogues implement presentation only.
- **Documented** covers operator descriptions, reported outcomes and public records. **Experimental** applies to Ollo patch execution, the separate Claux coordinator branch, BenchmarkOS and Seed Bank. Their code has no implied deployment.
- **Planned** covers future machines, website and milestones. Workflow reconstruction, composition opportunities and effort estimates are **inferred**. No operator was interviewed.
- Matrix EXISTING means locally implemented within a stated scope. DUPLICATED means multiple owners overlap. COMPOSABLE means an operator can plausibly join existing outputs without production code. PARTIAL identifies missing coverage. MISSING is bounded to these paths. UNVERIFIED lacks sufficient evidence. NOT_REQUIRED is a scope decision.

## Discoveries that change ownership

ARF already represents human specs and step dependencies. Osmosis preserves
handoffs across sessions. Ollo binds a proposed edit to a constrained check
and a separate promotion request. These three discoveries remove most of the
case for a central task engine. Claux has conversation-scoped
task IDs in src/tools/managed_task.rs. Both revisions contain this mechanism.

Agents of Empires fingerprints manifests and verifiers. BenchmarkOS has patch
validation and mock scenarios but no commit. Noware isolates delivery overhead.
Model Fingerprint probes endpoint behavior while High Inference catalogues
candidates. These answer different questions about a model. Replaybook's
Compose pack and NixOS pack require different execution environments.

Seed Bank is present under Berth, outside the inspected commit. Its bank/protocol.py
schedules and scores trials. The 76 summary IDs were checked independently.
The report's 17/20 versus 12/20 comparison is self-reported, with preparation
failures retained and uncertainty crossing zero. An authenticated stale article
can still be wrong for a freshness criterion. No preservation guarantee follows.
See the uncommitted path hashes in Berth's record.

Skillz distributes skill subtrees. SDD evaluates negative controls. Tuishot
covers render buffers, Tributary adds interaction. Specimen offers a type
preview boundary. General Purpose Design and Moist have distinct test suites.
The blog and moist-research already provide publication channels. A public
announcement remains an editorial decision.

No separate QuackersOS implementation or named Smew inspection was identified.
Little Rack appears as a hosting proposal in the blog, without a verified
service. The loose ../skills directory lacks a Git root here. The applicable
foundation skill was found in SDD. Private deployment state, account data,
unlisted repositories and live runner availability remain outside the evidence.
