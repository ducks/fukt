> Historical M1 scope. [ADR 3](decisions/0003-absorb.md) closes the separate workflow proposal.

# Portable engineering workflow

Milestone 1 supersedes the M0 proposal for a control plane. Fukt's contribution
in this trial is a repeatable way to pack and check an interrupted task. There
is no server, shared state, task API, provider integration or approval engine.

```mermaid
flowchart LR
    Source[Git revision and fixtures] --> Package[Portable directory]
    Operator[Objective and constraints] --> Package
    Native[Checkpoint diff and native logs] --> Package
    Control[Fault patch and expected failure] --> Package
    Package --> Check[Check supplied digests]
    Check -->|mismatch| Stop[Stop and report drift]
    Check -->|match| Replay[Clean local copies]
    Replay --> Test[Native make test]
    Test --> Resume[One bounded test edit]
    Resume --> Return[Diff and fresh logs]
    Return --> Human[Human review pending]
```

The diagram describes the tested package path. The conventional comparison
used a prose control description and the native Python recipes. An independent
replay applied each returned patch and injected a different fault. See
[results](transfer-results.md) and [ADR 2](decisions/0002-portable-inputs.md).

## Ownership and trust

- The repository owns behavior, tests and the Make target. Its MIT license
  travels with the exact subset. The export is a convenience for offline
  readers. It carries no upstream Git history or proof of origin.
- The producer owns the objective, decision history and input selection.
  The handoff binds source, checkpoint, logs and control with SHA-256. If
  the source cannot be redistributed, arrange approved access separately
  and mark offline replay unavailable.
- The recipient independently inspects instructions, takes a fresh copy,
  verifies observations before editing and returns a delta. No host access
  is implied by the files. A failing control is expected only for its named
  assertion. There is no fallback to agent-reported success.
- The reviewer keeps the original and reproduced evidence distinct. Approval
  remains external. Hashes do not prove identity or protect against replacing
  both content and manifest. The [threat model](threat-model.md) remains
  relevant, especially for untrusted Makefiles.
- The offline test script is specific to this one case. It replays submitted
  artifacts. It does not drive agents, infer commands from repositories or
  implement any runner protocol.

## Existing ecosystem

The inventory remains a dated M0 snapshot. Native tools remain independently
useful. These source relationships were observed in M0, outside the M1 test.

```mermaid
flowchart LR
    Hatchery -->|inventory 1.0| Inbox[Scrapyard review inbox]
    Replaybook -->|run-claux.sh| Claux
    Replaybook -->|codex.sh| Codex
    Osmosis -->|native worker| Codex
    Claux --> Checks[Managed verification artifacts]
    Claux -->|provider stream| API[Model endpoints]
    Mux[llm-mux] -->|HTTP or Claude API| API
    Registry[Moist project JSON] --> Site[Moist static site]
    Pond[pond-nix] --> Config[Woodpecker configuration]
```

```mermaid
flowchart TD
    ARF --> Specs[Specs and dependencies]
    Osmosis --> Context[Context and review prompts]
    Ollo --> Patches[Staged Cargo verification]
    SDD --> Controls[Skill controls]
    Berth --> Faults[Network fault tests]
    Tributary --> PTY[Interactive terminal tests]
    Replaybook --> Incidents[Scenario evaluation]
    ROI --> Activity[Activity reports]
```

See the [native interfaces](native-interfaces.md) for possible inputs.
The [M0 design](milestone-0-architecture.md) is retained as historical context.
