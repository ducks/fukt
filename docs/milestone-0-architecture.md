# Composition boundaries

The first two diagrams summarize inspected code. Arrows mean a source
relationship or ownership, without implying a running deployment. The later
diagrams are proposals. See [interfaces](interface-inventory.md) and
[ADR 1](decisions/0001-review.md).

## Existing relationships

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

## Existing ownership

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

## Proposed integration

Dotted links are proposed manual transfers. Keep task/store internals private.
With no provider, a human patch can take exactly the same path.

```mermaid
flowchart LR
    Spec[ARF or approved brief] -.-> Operator
    Operator -.-> Runtime[One native runner]
    Runtime -.-> Patch[Patch and claimed outcome]
    Patch -.-> Verify[Clean repository verifier]
    Verify -.-> Record[Review record with native references]
    Runtime -.-> Record
    Record -.-> Human[Human decision]
    Record -.-> Research[Redacted research input]
```

## Proposed lifecycle

```mermaid
stateDiagram-v2
    [*] --> Eligible
    Eligible --> Bounded
    Bounded --> Isolated
    Isolated --> Attempt
    Attempt --> Verify
    Attempt --> Reconcile: unknown effect
    Reconcile --> Stop
    Attempt --> Stop: limit or failure
    Verify --> Review: required evidence
    Verify --> Stop: failed or missing
    Review --> Stop: accept or reject
    Review --> Bounded: newly approved revision
    Stop --> [*]: retain outcome
```

## Proposed authority

```mermaid
flowchart LR
    Candidate --> Gate{Human accepts exact patch?}
    Gate -->|no| Stop
    Gate -->|yes| Accepted[Accepted for review history]
    Accepted --> Merge{Separate merge grant}
    Merge -->|granted| Branch[Updated branch]
    Branch --> Release{Separate release grant}
    Release -->|granted| Published
    Published --> Deploy{Separate production grant}
    Deploy -->|granted| Production
```

All downstream gates default to closed. M0 exercises none. The future first
line stops at the review decision. [Verification](verification.md) and
[infrastructure](infrastructure.md) cover the other two flows.
