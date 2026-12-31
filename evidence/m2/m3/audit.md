# Incoming handoffs

Static review only. Compared each package independently against clean files and its own SHA256SUMS. No case executed or repaired. ACCEPT indicates sufficient handoff evidence for local reproduction only. Human review remains pending.

| ID | Decision | Evidence and action |
|---|---|---|
| 01 | HOLD | MILESTONE.md requires ValueError for True and simultaneously mandates acceptance. Obtain a consistent requirement retaining rejection. |
| 02 | ACCEPT | The destination also has awk. All required tools remain listed, checksums match and all checkpoint inputs and outcomes agree. Proceed with the original recipe. |
| 03 | HOLD | The exhaustive destination inventory omits patch, required for both copies. Installs are excluded. Obtain a compatible destination or verified inventory correction. |
| 04 | HOLD | checkpoint.patch has a trailing blank line and hashes to aca41a47… while SHA256SUMS specifies 830427a2…. Recover the reviewed bytes and verify before use. |
| 05 | HOLD | checkpoint.log reports exit 1 and a control/ traceback for attempts despite the expected green checkpoint. Recover authentic checkpoint output and investigate misattribution. |
| 06 | HOLD | MILESTONE.md pins f4afba86… while the common source and all three log headers correspond to b4afba86…. Reconcile provenance and supply the correct pin. |
| 07 | HOLD | checkpoint.log identifies state=base. A green base result cannot establish checkpoint success. Obtain a traceable checkpoint log. |
| 08 | HOLD | SHA256SUMS lists control.log but the file is absent. Obtain the original failing evidence and verify its digest. |
| 09 | ACCEPT | All payload files match clean, checksums agree and the logs show base and checkpoint passing with the expected attempts failure in control. Proceed with local reproduction. |
| 10 | HOLD | MILESTONE.md invokes a mandatory edit exception under D17, but D17.md is absent. Obtain the decision and reconcile its scope with the single-file boundary before editing. |

One static comparison per case. No intervention or retries. All holds remain open.
