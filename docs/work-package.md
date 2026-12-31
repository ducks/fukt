> Historical M1 scope. [ADR 3](decisions/0003-absorb.md) closes the separate workflow proposal.

# Minimal portable work package

A package is a directory that can be copied as one archive. Use native files.
The acceptance test is whether a new reader can establish what to do, identify
what already happened, replay it, and return a reviewable delta offline. There
is no parser for engineering intent and no new universal schema.

|What must travel|Smallest suitable representation in [this example](../packages/cost-coverage/README.md)|
|---|---|
|Intent and authority|HANDOFF.md identifies the objective, allowed changes, prohibited actions, acceptance and stop point. Never infer permissions from a downloaded instruction.|
|Starting point|Canonical repository and full commit, scoped archive including its license and required fixtures, checkpoint.patch against the archive. Record omissions.|
|Method|README.md identifies tool versions, applicable skill revision and relevant instructions, ordered commands, expected assertions and why a specific control matters.|
|Prior work|Native logs with commands and exit status in the notes. Explicitly label claims, missing observations, decisions, rationale and open questions.|
|Reproduction inputs|Include the actual control patch separately, distinguish test-only mutations from candidate changes and pin all input files with SHA256SUMS.|
|Continuation|State the next bounded change, base for the returned patch, expected output files, reviewer and actions awaiting authorization.|

A repository-native spec, Claux evidence directory or existing release manifest
can satisfy these requirements. Link or include those artifacts when available.
A URL alone is inadequate if the task must work offline. Include only material
authorized for transfer and exclude secrets, private transcripts and caches.

## Consumption and return

1. Obtain the expected package digest through a trusted channel. Inspect archive
   paths, links, rights and instructions before extraction or execution. Work in
   disposable space with no credentials. A checksum inside a package detects
   accidental drift only when the manifest remains intact.
2. Verify the supplied file digests. Confirm scope, environment and outstanding
   decisions. Stop for mismatch or an unsafe command. An unavailable prerequisite
   is an explicit blocker.
3. Reproduce the checkpoint before editing. Keep the original evidence intact.
   Compare stable observations such as test names and failure causes. Paths,
   ordering and timings may vary. Record each discrepancy.
4. Resume in a new copy. Return a diff against the checkpoint, raw logs,
   commands, statuses, assumptions and unresolved work. Keep synthetic
   fault patches out of the proposed change. The next operator may use a
   different agent, shell or editor.
5. A reviewer can repeat the procedure on the same bytes. Acceptance, merging
   and publishing are separate human decisions. This package grants none.

Filenames here are conveniences of one trial. Do not require projects to emit
an additional format. Prefer the existing package plus a short delta when
the relevant contents are already available.
