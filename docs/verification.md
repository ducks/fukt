# Evidence and verification

Proposed rule for every acceptance criterion. Keep separate observations with
the actor, subject digest, environment, time, expected effect and actual result.
Status is pass, fail, missing, skipped with reason, or unknown after interruption.
Only an explicit human scope decision makes a check inapplicable. Required
missing or failed evidence prevents a positive recommendation.

```mermaid
flowchart LR
    Author --> Claim
    Patch --> Tests
    Patch --> Probe[Live behavior probe]
    Tests --> Store[Reviewer-controlled evidence]
    Probe --> Store
    Claim --> Store
    Patch --> Clean[Separate operator and clean environment]
    Clean --> Repeat[Independent observations]
    Repeat --> Store
    Store --> Compare[Compare against each criterion]
    Compare --> Decision[Scoped human decision]
```

A claim is attributed text. A test pass needs named assertions, nonempty
execution and an exit status. Observed runtime success needs an interaction
and captured state change. Independent reproduction requires a different
trusted actor or independently administered verifier, fresh inputs and a
matching outcome. Human approval binds a specific change and purpose.
These are separate facts. A reviewer can accept a limited scope while runtime
coverage remains unknown. A second summary of the same trace adds no evidence.

## Strongest relevant probes to require

Based on [source paths](source-index.md). The right column is proposed acceptance
work, not a claim that the cited suite already asserts every condition.

|Surface and source|Exercise and retain|
|---|---|
|CLI · ARF src/main.rs and lib.rs|Run a real binary on valid and malformed specs in scratch space. Compare exit, stderr and unchanged invalid input.|
|TUI · Tributary tests/terminal.py and recovery.py, Tuishot diff.rs|Drive keys through PTY, interrupt stream, assert recovered text and input responsiveness. Save transcript and separate render diff.|
|Web · getmoist.dev tests/browser/site.spec.mjs|Build and serve locally, drive keyboard paths, check accessible names and Axe output at 320, 390, 768 and 1440 widths. Keep failing trace.|
|Distributed · Berth fault.rs, Seed Bank protocol.py, Yhteys peers.py, Majakka reader tests|Record initial publication, remove an origin, observe fresh peer retrieval, compare authenticated sequence, heal and retry. Reject stale success.|
|Infrastructure · replaybook-infra 001, Trickle lab and pond-nix drill|Prove 502 before intervention, require expected body after repair and again after service restart. Retain failed boots. Run only in disposable lab.|
|Hardware · Fapper check_fap.py and hil.rs|Inspect package, compare simulator output, then require separately approved physical launch and observable navigation. Record firmware and cleanup.|
|Mobile · Unabridged tools/smoke.py|Use adb with fixture, inspect UI, restart playback and verify position. Separate emulator from physical evidence.|
|Static sites · General Purpose Design scripts/screens.cjs and moist-research tests/check.py|Validate generated links, keyboard flow, layout captures and font fallbacks. Check content rights before publishing.|
|Research · Noware study.py, Replaybook manifest and BenchmarkOS scenario.py|Freeze cohort, inputs, budgets and grader, include counterexamples and failed starts, rerun baseline and report dispersion.|

## Dimensions of a review

1. Correctness requires a reproducer that fails before the patch and passes after. For parsers add malformed boundary inputs or property tests when justified.
2. Runtime behavior requires the appropriate live probe above. A mock can close a fixture criterion only.
3. Architecture requires a diff against allowed paths, dependencies and ownership. Inspect changes to build scripts and test oracles separately.
4. Security requires negative controls for denied reads, writes, egress and excessive resource use within an authorized disposable fixture. SDD's missing-fence and missing-timeout controls illustrate sensitivity testing.
5. Performance requires paired baseline and candidate conditions, warmup policy, repeated samples and a predefined tolerance. Report failures alongside latency.
6. Reproducibility requires a clean second run with pinned source, tools and data. Compare normalized outputs and account for nondeterminism. Matching cache hits alone are insufficient.
7. Acceptance requires mapping each criterion to observations and unresolved exceptions. Record explicit rejection or revision when proof is incomplete.

Keep the oracle outside the editable tree or independently review its digest.
A deliberately broken fixture must fail. If it passes, invalidate the suite's
claim. Preserve bounded raw evidence privately, redacted derivatives separately,
and mark truncation. This milestone tested its own research tooling only.
