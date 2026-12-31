# ADR 3 · Absorb handoff practices into the engineering foundation

Decided 2026-12-31 for the scope of this research. Supersedes the question
left open by [ADR 2](0002-portable-inputs.md). No change to SDD or any
other sibling is made by this decision.

## Evidence and alternatives

The [matched trials](../m2-results.md) and [cost analysis](../m2-costs.md)
provide no replicated advantage for C over B. Ordinary files and a checksum
manifest carried everything needed to resume both tasks. Retain the practice
where it fits an existing engineering skill.

|Possible home|Assessment|
|---|---|
|Standalone product|Reject. No missing execution or verification service was required.|
|Separate portable specification|Reject. Equivalent B instructions yielded identical patches and decisions.|
|Existing skill|Select. An optional checklist fits SDD codebase-foundation's native tests, evidence and release guidance.|
|Canonical factory document|Useful as a concise map of responsibilities and authority, independent of Fukt. The source index already supplies a dated reference. No measured need for a new authoritative project registry.|
|Retired research|Preserve the repository as an experiment, without an active product roadmap. Retiring the practices as well would discard useful, inexpensive checks.|

## Factory-level assessment

A common Moist operating methodology is plausible even if each project keeps
its own interfaces. The [M0 source index](../source-index.md) supports these
existing owners. This table is a recommendation, not an assertion of adoption.

|Stage|Existing owner or practice|Minimum common expectation|
|---|---|---|
|Plan|ARF or the repository milestone|Pin the objective, acceptance, constraints, open questions and decision owner.|
|Prepare|SDD and Skillz, repository Make and Nix|Review applicable skills and commands. Identify the revision, prerequisites and permission boundary.|
|Execute|Operator-selected Claux, Codex through Osmosis, or a human|Record the native attempt reference. Keep llm-mux routing optional.|
|Choose equipment|Hatchery and reviewed Scrapyard observations, existing CI or a local host|Confirm actual readiness and authority separately. Hardware listings never grant access.|
|Verify|Repository tests, Claux checks or Replaybook scenarios|State which behavior was actually exercised. Include an appropriate failing control and preserve missing evidence.|
|Transfer|Ordinary project files and existing handoff mechanisms|Link scope, starting bytes, proposed diff, observations, rationale, remaining work and human decisions. Pin artifact digests when exact replay matters.|
|Decide|Human reviewer and release operator|Reproduce from a fresh copy. Keep acceptance, merge, publishing, destructive action, secrets, budget changes and deployment as distinct grants.|

## Suggested addition to an existing skill

For interrupted work, leave the exact revision, objective, constraints,
decision rationale and next bounded action. Supply the native verification
command, prerequisites, expected outcomes and actual evidence, including
missing observations. Include the original diff and negative control when
needed. Check trusted digests for exact transfers. Reconcile discrepancies
before proceeding. Return a reviewable delta and keep human authority explicit.

This wording requires no Fukt-branded format, daemon, dependency or migration.
A canonical methodology may reduce ambiguity. This study did not measure its
organization-wide effect. The decision closes the standalone product question
for the present evidence.
