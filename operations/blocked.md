# Holds · 2026-12-31 UTC

**C · Claux [#51](https://github.com/ducks/claux/issues/51)** remains open and unassigned. The reporter observed two selection steps per single arrow or j/k press in the Windows model picker on official x86-64 version 20261227.0.0. Windows Terminal, WezTerm and conhost are named. The report supplies reproduction steps but no controlled local trace. Local and public tips differ.

To release the hold, obtain owner confirmation of the intended build and terminal version, an explicitly authorized Windows 11 x86-64 host, a verified affected binary and Rust build capability for the chosen revision, three or more fake profiles with no credentials or provider requests, and permission to collect a sanitized one-key input and selection trace. Agree who can independently repeat it. Expected movement is one row per press. Compare the release and pinned candidate separately. A key-release explanation remains a hypothesis. No Windows environment was provisioned.

**Hatchery physical rehearsal** is a deferred roadmap dependency outside execution scope. docs/roadmap.md and docs/physical-compatibility.md require an owner-approved physical variant, firmware policy, image and human observation. A fixture or a VM cannot satisfy this gate. [Availability](../infrastructure/inventory.md) remains unconfirmed.

No unresolved failed M0 verification gate. Narrow evidence limits remain in [review](review.md). Missing B authority is a portfolio-wide stop recorded in [decisions](decisions/authority.md).

**L-test · Order 001 at 22:16 UTC** · Jake or delegated environment owner must confirm a complete, authorized offline input set and sufficient isolated scratch for two copies. Read-only comparison of the 251 distinct registry name/version pairs in llm-mux Cargo.lock against default ~/.cargo/registry/cache/*/*.crate filenames found 44 absent, including anyhow-1.0.101. This is a readiness warning. Target-specific dependencies, alternate approved caches and actual buildability remain unverified. No Cargo build or fetch attempted. Use an existing prepared environment if available. A network fetch or new resources would require separate approval.

**C update** · #51 still open, no assignee or comments at intake. No new Windows evidence. Jake owns host authorization and designation of the reproducer. Hatchery physical testing remains deferred to its project owner. Neither hold reserves a slot.
