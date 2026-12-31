# Decisions for Jake · 2026-12-31 UTC

All four local M0 pins still match the checked sources and default tips at the Order 001 refresh. The following are historical, independently checked outcomes. Implementation or investigation and scoped verification are complete. **No recorded human review, acceptance, merge or release.** No new project tests ran in Order 001. Frozen checksums matched, so the original results remain applicable to those exact artifacts within their stated scope. Jake owns each next decision below or may name the relevant project maintainer.

|Return|What the independent check established|Decision still required|
|---|---|---|
|R · Replaybook [patch](../research/operations/cycles/R/change.patch) · [check](../research/operations/cycles/R/inspector.log)|Exit 137 no longer blames codex-helper. Isolated classifier tests and 16 additional cases passed.|Confirm real log separators before accepting. Space plus another field without a comma fails. Free text may still match. No full guest evidence.|
|M · Majakka [patch](../research/operations/cycles/M/change.patch) · [check](../research/operations/cycles/M/inspector.log)|Boolean schema rejected before output. Numeric 1 and 1.0, links and escaping preserved.|Decide numeric compatibility and whether direct renderer coverage suffices. The [M-cli proposal](next.md) addresses stdin only. Malformed nested records remain untested.|
|L · llm-mux [#72](https://github.com/ducks/llm-mux/issues/72) · [audit](../research/operations/cycles/L/auditor.log)|Unix guard added by 73dc1dd, retained at src/process.rs:307. Compiler target flags confirmed. No Windows execution.|Current open ticket explicitly permits that guard. Owner can accept the disposition and separately authorize closure. No patch proposed.|
|N · Noware [calculation](../research/operations/cycles/N/maker.log) · [check](../research/operations/cycles/N/inspector.log)|Seven checks and byte-identical report and CSV. Repeat deployment medians 3032.62 and 3886.34 ms local and remote.|Decide reuse of the saved comparison. Three blocks on one target and peer cannot isolate SSH overhead or predict a new deployment.|

**Separate risk referral.** llm-mux [#25](https://github.com/ducks/llm-mux/issues/25) remains open. Ask Jake to assign a security owner and decide shell interpolation policy before automating such workflows. This is an issue report, with no new security testing or confirmed current exposure.

Record decisions via [review](../playbooks/review.md). An accepted candidate still requires a separate grant for any upstream action.
