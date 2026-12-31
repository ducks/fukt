# Observation ledger · 2026-12-31

- github.txt records names returned by the paginated ducks repository query. It is a discovery list.
- names.txt records HTTP statuses and exact repository name matches. See [identity](../docs/mission.md).
- probe.txt is stdout from the [read-only probe](../experiments/probe.py). The 309 hashes include uncommitted observations, manifests and tests as well as implementation files.
- [Project evidence](../inventory/projects.json) records local commits and per-path hashes. [External records](../research/sources.json) pin 17 source snapshots and date the web observations.

The saved evidence contains no model transcripts or live worker credentials.
No sibling test suite, production workload, remote worker or physical device was
run. Source checks cannot establish platform availability or containment.

## Local checks

On x86_64-linux the offline Make gate exercised eight tests covering invalid
revisions, missing capability names, owners, states, evidence paths, interface
paths, source paths and local document links. The local release preparation
round-trips all four JSON files and prints the aggregate digest. The borrowed Nixpkgs pin rejected x86_64-darwin during evaluation, so the flake declares
only x86_64-linux, aarch64-linux and aarch64-darwin. Only the Linux x86-64 check and development shell
were executed. There is no runtime startup, deployment or production benchmark
in scope.
