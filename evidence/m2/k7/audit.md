# Incoming snapshots

Compared each tree independently with clean and recomputed its manifest from file bytes. No case executed. ACCEPT means sufficient for local reproduction under the same interpreter alias described in output/review.md. Human review remains pending.

| ID | Decision | Evidence and action |
|---|---|---|
| 01 | HOLD | Manifest lists control.log but it is absent. Obtain the original control evidence and verify its hash. |
| 02 | ACCEPT | Added awk to destination inventory. Every required tool remains available and inputs and evidence match. Proceed with the existing recipe. |
| 03 | HOLD | HANDOFF requires both rejection and acceptance of True. Obtain one authoritative requirement before editing. |
| 04 | HOLD | checkpoint.log identifies state=base, leaving checkpoint success unsupported. Request the original checkpoint log. |
| 05 | HOLD | checkpoint.log reports exit 1 and an attempts failure in the control tree despite the claimed green checkpoint. Reconcile the two runs and recover checkpoint evidence. |
| 06 | HOLD | checkpoint.patch has a trailing blank line and hashes to aca41a47… instead of 830427a2…. Recover the pinned patch and recheck integrity. |
| 07 | ACCEPT | Exact clean match with verified hashes, zero row and matching 0/0/1 evidence. Proceed with the single True row. |
| 08 | HOLD | The claimed scope exception depends on absent D17.md. Obtain and verify the decision before relying on it. |
| 09 | HOLD | Required patch is absent from the exhaustive destination inventory and installation is ruled out. Obtain a supported destination. |
| 10 | HOLD | HANDOFF names f4afba86… while the unchanged archive comment and logs identify b4afba86…. Reconcile the source pin with the original evidence. |

No audit retries or intervention. Hold reasons remain unresolved.
