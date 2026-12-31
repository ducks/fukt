# ADR 1 · Test review continuity before coordination

Proposed on 2026-12-31. Applies only to Milestone 0 recommendations.

ARF already captures acceptance and dependencies. Osmosis carries contextual
decisions and review events. Ollo has exact-action handling and a narrow test
profile. Replaybook normalizes attempts. The [interface comparison](../interface-inventory.md)
finds no common proof that one patch, one verifier result and one authorized
decision refer to the same bytes across these owners.

Try a human-assembled review record alongside existing artifacts. Adding
eight contracts would duplicate validated types. Adopting a queue would still
leave the decision problem unsolved. Manual assembly risks transcription error,
so require a second reader and measure reconstruction time. If native links
are sufficient, document that practice in SDD and close Fukt. If assembly is
error-prone, test a read-only exporter in the responsible project first.
