# ADR 2 · Preserve the verification inputs

Accepted for Milestone 1. Supersedes the proposed new review record in
[ADR 1](0001-review.md) for this workflow.

A conventional handoff already supported successful engineering transfer in
the [paired trial](../transfer-results.md). Both recipients reconstructed
the same negative control. Adding a second task representation has no demonstrated
benefit here. Preserve ordinary Markdown, native output, the starting bytes,
diffs and checksums. The portable artifact is the reviewed directory.

A subsequent controlled substitution removed one test subcase while preserving
the test count and expected control failure. A pinned digest caught the change.
That justifies a checksum list, already available in standard tools. It does
not justify a verifier service, agent adapter or evidence database.

Costs include preparing an export, checking redistribution rights and keeping
commands current. When a project already ships these materials, reuse them
directly. Retire the extra handoff steps if a comparable project-native
manifest covers the same inputs. Operator identity and independent approval
remain external responsibilities.
