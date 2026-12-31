# The physical floor

As of 2026-12-31 the [published catalogue](https://scrapyard.getmoist.dev/)
and local scrapyard-site pages agree on machine descriptions. Public pages
also include analytics markup. The dated blog post in jakegoldsborough.com,
content/blog/2026/enter-the-scrapyard.md, gives the proposed aliases.
These are records, not a reachability test.

|Asset|Documented configuration and status|Unresolved|
|---|---|---|
|[Urho](https://scrapyard.getmoist.dev/build-urho-d550d71ee382.html), future Mallard|In service per catalogue, Manjaro, i7-7700K, 32 GB, GTX 1060 6 GB, SATA SSDs 500 GB and 1 TB|actual free memory, driver, GPU runtime, network and worker grant|
|[Eider](https://scrapyard.getmoist.dev/build-eider-0592019a52e6.html)|Planning, Supermicro X10DRL-iT, two E5-2630 v3, 16 cores / 32 threads, eight ECC slots, 13 bays, dual 10GbE and dual 1GbE, IPMI, intended NixOS|commissioning, installed RAM, disks and accelerators|
|[Wigeon](https://scrapyard.getmoist.dev/build-wigeon-20d655ac3ef6.html)|Planning, X99 Extreme4, E5-1620 v3 and 16 GB, proposed NixOS|assembly, storage and network|
|[Shared network](https://scrapyard.getmoist.dev/build-shared-network-infrastructure-c45a99930a4a.html), Gadwall per blog|ICX7450-48P and two 40G modules listed for testing|links, VLANs and operational status|
|Smew|Apple Silicon Mac mini is a brief seed only|identity, architecture, macOS version and every capacity claim|

Intel entries suggest x86-64. No fresh per-machine report establishes
virtualization flags, KVM access, container runtime, isolation, available
toolchains, model runtime, power, free storage or working routes. Hatchery's
tagged example says Fixture CPU and Macmini6,2. It cannot identify Smew.
The sample passes only the [probe subset](../experiments/README.md).
Hatchery's asset details and diagnostics are sensitive. Use redacted reports
and Scrapyard review. No private inventory rows are published here.

## Recorded assets and proposed matching

Solid edges mean catalogue membership only. No verified physical cables or
worker registrations were found. The dotted path requires new evidence.

```mermaid
flowchart TD
    Catalogue --> Urho
    Catalogue --> Eider
    Catalogue --> Wigeon
    Catalogue --> Switch[Shared network]
    Fresh[Authorized fresh report] -.-> Review[Operator checks current capacity]
    Review -.-> Pool[Eligible for one bounded job]
    Requirements -.-> Pool
```

Use a dated operator worksheet with asset reference, observed OS and ISA,
free RAM and disk, required tools and versions, supported isolation, permitted
network destinations, device exclusivity, grant expiry and maximum workload.
Match all requirements, reserve one slot manually and recheck before use.
Unknown, conflicting or expired facts fail closed. Host choice is an operator
override only within the eligible set.

|Job|Additional required proof|
|---|---|
|Linux build|x86_64 Linux, pinned compiler, offline dependency closure|
|Apple verification|arm64 Darwin, compatible SDK and real test target|
|GPU inference|specific backend, measured free VRAM, model digest and successful smoke inference|
|Incident simulation|disposable guest, validated hypervisor, isolated network and reset test|
|Flipper validation|operator-selected serial device, firmware, backup and write permission|
|Browser|pinned browser, fonts, viewport and local-only server|

Use pond-nix as configuration precedent, Virshle as a management candidate
and Replaybook for incident guests. None proves that these machines are
provisioned. Little Rack is a documented hosting idea. No network changes,
installation, worker dispatch or remote readiness checks were performed.
