# Execution capacity

2026-12-31 UTC · This session observed Linux x86_64 via uname, Git, Bash, Python, Nix and Rust 1.94.1 in rustup's installed list. Local use is limited to requested inspection and headquarters checks. No approved B job or remote use. Do not infer the hostname from these tools.

The [published catalogue](https://scrapyard.getmoist.dev/) and [dated descriptions and aliases](../docs/infrastructure.md) are reference material. Catalogue names checked 2026-12-31. Hardware details below are recorded descriptions, with Intel x86-64 inferred. No machine availability, lease, current OS installation or free capacity was verified. Every named asset has **no execution grant**.

|Name|Recorded state, OS and architecture|Possible use and unmet condition|
|---|---|---|
|Mallard / Urho|Urho listed in service, future alias. Manjaro, i7-7700K, 32 GB, GTX 1060|Linux builds or GPU tests after owner confirmation, driver and memory checks|
|Eider|Planned Supermicro, dual Xeon E5-2630 v3, NixOS intended|Private VM experiments after commissioning, RAM, virtualization and isolation checks|
|Wigeon|Planned X99, Xeon E5-1620 v3, 16 GB, NixOS intended|Build verification after assembly and toolchain confirmation|
|Smew|Proposed Apple Silicon Mac mini, macOS ARM64 unverified|Native portability only after an actual inventory and grant|
|Gadwall|Switch designation from earlier notes, ICX7450-48P under consideration, OS and architecture unknown|Network infrastructure only. No confirmed routes or segmentation|

Check redacted, operator-provided Hatchery inventory and diagnostic dates before changing these rows. Record source, exact machine, scope and expiry. Hatchery at [the observed revision](../operations/reports/screen.md) documents untested physical targets in docs/physical-compatibility.md and an x86-64 image unsuitable for Apple Silicon. No device scan, boot, SSH probe or remote workload was attempted.

Current local tools fit document checks. [Proposed L-test](../operations/next.md) still needs offline build inputs and isolation. No asset supplies the verified Windows prerequisite for [Claux](../operations/blocked.md). Distributed labs need private networks and reversible fixtures. Physical verification requires a custodian and exact device. Never treat a catalogue entry as a dispatch target.

## Order 001 · local observation, 2026-12-31 22:16–22:18 UTC

Linux x86-64, nproc 8, rustup lists 1.94.1. df reported 2,239,266,816 bytes available on /tmp and 16,614,924,288 on the checkout filesystem (99% used). Temporary space cannot hold two full 2 GiB reservations. Recheck before any job. Request owner-approved quota-backed scratch or an existing prepared offline workspace. Do not clean unrelated files.

PATH exposed codex and claude, Bash, cargo, Nix, timeout, bwrap, ssh, crontab, systemctl and systemd-run. Neither claux nor llm-mux resolved. No agent CLI, provider credential or billing test was run. The current interactive coordinator is usable for Class A. No execution provider is approved for a job. The host advertises cgroup v2 CPU, memory and PID controllers. Delegation and sandbox effectiveness remain untested. No macOS ARM64, Windows or remote environment was established. No new asset-level Hatchery reports were provided.

Existing Actions runs provide project-specific evidence. Tributary .github/workflows/ci.yml uses Ubuntu, Rust and pyte for make ci and native-check. It cannot satisfy Claux's Windows gate. The smallest unblock for C is access to an already provisioned owner-approved Windows 11 machine with the [specified fixtures](../operations/blocked.md). For L-test confirm a usable cache and storage before any build. For M-cli confirm a restricted Python-only sandbox and a separate verifier. No infrastructure changes requested by the coordinator.
