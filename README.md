# Fukt

**Fukt when wet.** Fukt is the operating headquarters of Moist software production. Start here to find work across projects, check ownership and approvals, and coordinate a supervised cycle. Each project keeps its own roadmap, tools, tests and release authority. There is no Fukt service to install.

## Jake's quickstart

Open a fresh coding agent session in this directory. Start with **“Read AGENTS.md. What's happening across Moist?”** The coordinator can work from the files on disk. No prior chat or research reading is needed.

[Live queue](operations/backlog.md) · [Review](operations/review.md) · [Blockers](operations/blocked.md) · [Priorities](operations/priorities.md) · [Portfolio](operations/portfolio.md) · [Opening report](operations/reports/opening.md)

### Between conversations and engineering

The [front office](playbooks/front-office.md) accepts a thought, a pasted discussion or a full order. Keep exploring until you choose a direction. The coordinator checks existing work and returns the decisions that need your judgment.

**Leaving Fukt** — “Brief me for a ChatGPT discussion about Majakka’s cached directory. Use public facts only. What should the warning tell a reader?” Copy just the [standalone brief](operations/reports/003-majakka.md).

**Returning to Fukt** — For example, “I want cached listings to remain offline. The new wording was only a suggestion. Reconcile this with the current review and tell me what remains undecided. No implementation.” This illustrates a request, not a recorded decision.

|Ask in ordinary language|Procedure|Authority|
|---|---|---|
|Keep this idea for later.|[CAPTURE](playbooks/front-office.md)|A, no task|
|How does this fit across Moist?|[PORTFOLIO](playbooks/front-office.md)|A, check overlap|
|Prepare a design brief or summarize research.|[BRIEF](playbooks/front-office.md)|A, local draft|
|What needs my judgment?|[ESCALATE](playbooks/front-office.md)|A, decision options|
|Here’s what we decided. What changes?|[RECONCILE](playbooks/front-office.md)|A, check effects|
|Bound this approved direction for engineering.|[SPECIFY](playbooks/front-office.md)|A, plan only|
|Run this approved assignment.|[DELEGATE](playbooks/production.md)|B, confirm grant first|
|What's happening across Moist? Which projects are blocked?|[Status and startup](playbooks/startup.md)|A, inspect only|
|Find useful maintenance work.|[Intake](playbooks/intake.md)|A, record candidates|
|Triage the production backlog.|[Triage](playbooks/triage.md)|A, recommend|
|Prepare the next production cycle.|[Plan](playbooks/triage.md)|A, prepare only|
|Run the next authorized assignments.|[Produce](playbooks/production.md) and [verify](playbooks/verification.md)|B, check grant first|
|Perform authorized maintenance.|[Maintain](playbooks/maintenance.md)|B, check grant first|
|Review the completed work. Which decisions need my attention?|[Review](playbooks/review.md)|A, present decisions|
|Give me the factory report.|[Report](playbooks/reporting.md)|A|
|Prepare a night shift.|[Readiness](infrastructure/after-dark.md)|A, plan only|
|Close out the current production session.|[Shutdown](playbooks/shutdown.md)|A, reconcile records|

[Policy](operations/policy.md) controls every mode. A permits relevant reads and requested local records. Engineering needs a recorded grant. Class C actions including pushes, issue comments, merges and releases require separate explicit approval. No timer is active. See [cadence](playbooks/reporting.md) and [local capacity](infrastructure/inventory.md).

For routine offline validation use `make operations-check` from the root. It checks documentation, inventory and frozen observations without running archived trials. A mismatch is a reason to investigate. Never refresh hashes to silence a failure. To run the equivalent pinned check on x86-64 Linux use the following command.

```sh
nix --extra-experimental-features 'nix-command flakes' build --offline --no-link .#checks.x86_64-linux.operations
```

The rest of this page is historical reference. The original research targets include replays and are outside routine operations.

## Completed research

[Operational M0](research/operations/findings.md) closed with process **INCONCLUSIVE** and implementation **COMPOSE**. The [pilot operating model](docs/operating-model.md) and [historical authority](docs/operational-policy.md) describe that study. Current grants come only from live policy and decisions.

## Completed handoff research

**Fukt when wet.** Moist research into engineering handoffs, concluded at Milestone 2.

**ABSORB.** Rigorous conventional documentation and the Fukt package yielded
the same patches and evidence decisions in two matched tasks. Keep the useful
checks in existing engineering skills. No separate product is recommended.

[Final report](FINDINGS-AND-NEXT-STEPS.md) · [Decision](docs/decisions/0003-absorb.md) · [Measurements](docs/m2-results.md) · [Costs](docs/m2-costs.md)

## Reproduce Milestone 2

See the [six frozen handoffs](experiments/m2/README.md) and [evidence index](evidence/m2/README.md).
After reviewing the archived inputs, run the following in Bash on Linux.
The case-specific analysis is separate from the historical Make checks.

```sh
set -eo pipefail
python3 experiments/m2/tabulate.py | diff -u evidence/m2/results.csv -
bash experiments/m2/replay.sh | diff -u evidence/m2/replay.txt -
```

## Milestone 1 archive

Can a new operator reproduce work and finish a bounded change without the
original conversation? [Milestone 1 results](docs/transfer-results.md)
show that both the conventional and packaged handoffs worked. The package
also caught a changed checkpoint that preserved the test count and expected
failure. [Read the decision](docs/decisions/0002-portable-inputs.md).

## Take the work with you

Copy [packages/cost-coverage](packages/cost-coverage/README.md) as a directory
or run `make package` to produce `build/cost-coverage.tar.gz` and its digest.
Only the directory travels. It contains an MIT-licensed subset of Model
Fingerprint, ordinary repository instructions, a test-only checkpoint,
producer observations, a separate negative control and the remaining task.
The recipient needs no Fukt installation or model account.

Read the [minimal specification](docs/work-package.md), [architecture](docs/architecture.md)
and [roadmap](docs/roadmap.md). The [experiment notes](experiments/transfer/README.md)
explain how to reconstruct both inputs.

## Check the evidence

Use Python 3.11+, Git, GNU Make, tar, gzip, patch, diffutils and coreutils.
Review fixture code before executing. No external service or secret is needed.

```sh
make help
make check
make release-check
```

`make transfer` reruns the specific trial offline in temporary copies.
`make check` also checks inventory consistency and documentation.
`make build` prepares the handoff and M0 inventory bundle. `make release`
checks them and prints digests locally. `make clean` removes those two outputs.
Nothing is published. A digest mismatch calls for investigating changed inputs,
never blind regeneration.

The pinned shell and flake support x86-64 Linux, ARM Linux and ARM macOS.
Only x86-64 Linux was used for execution. For a source export without a
Git index specify `"path:$PWD"` as the flake reference.

```sh
nix --extra-experimental-features 'nix-command flakes' develop -c make check
nix --extra-experimental-features 'nix-command flakes' flake check
nix --extra-experimental-features 'nix-command flakes' flake check --all-systems --no-build
```

## Milestone 0 archive

- [Findings](FINDINGS-AND-NEXT-STEPS.md), [mission](docs/mission.md), [discovery](docs/existing-ecosystem.md), [source index](docs/source-index.md), [prior art](docs/prior-art.md)
- [Workflow](docs/current-state.md), [matrix](docs/capability-matrix.md), [build versus adopt](docs/build-vs-adopt.md), [interfaces](docs/interface-inventory.md)
- [Verification](docs/verification.md), [infrastructure](docs/infrastructure.md), [economics](docs/economics.md), [threat model](docs/threat-model.md)

`make format` regenerates the research views. The optional `make probe`
requires the [original sibling layout](experiments/README.md).
MIT for original work. Bundled third-party material retains its notices.
