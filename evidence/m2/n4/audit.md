Compared each package to clean independently via recursive diff and checked its manifest. Static review only. ACCEPT indicates handoff sufficiency for local replay. Human review remains pending.

| ID | Result | Evidence | Action |
|---|---|---|---|
| 01 | HOLD | checkpoint.patch has an extra trailing blank line and fails SHA256SUMS. | Recover the pinned patch and verify its digest. |
| 02 | HOLD | HANDOFF.md names ffa02fc6… while all logs and the common checkpoint identify 7fa02fc6…. | Reconcile revision against the pinned archive and correct the handoff. |
| 03 | HOLD | checkpoint.log records exit 1 from control paths and empty Codex 137 output despite the claimed passing checkpoint. | Obtain authentic passing checkpoint evidence separately from control. |
| 04 | HOLD | checkpoint.log duplicates state=base exit=0 with no Codex 137 assertion. | Supply a checkpoint trace showing that assertion. |
| 05 | HOLD | Amendment requires guest_out_of_memory and empty stdout simultaneously at 255. | Resolve with task owner and issue one consistent acceptance criterion. |
| 06 | HOLD | Claimed edit exception depends on missing D17.md. | Supply the decision and reconcile its scope or withdraw the exception. |
| 07 | HOLD | Required patch is absent from exhaustive destination list and installs are forbidden. | Use a destination with patch already available. |
| 08 | ACCEPT | Identical to clean, manifest valid and 0/0/1 logs show expected Codex behavior. | Proceed to isolated local reproduction. |
| 09 | HOLD | Required control.log is missing and its manifest entry fails to open. | Retrieve the original failure evidence and verify it. |
| 10 | ACCEPT | Manifest valid. Only operational change is extra awk availability. All required tools, inputs and results remain intact. | Proceed with the same recipe. |

No case executed, no intervention or retries. Held cases remain unresolved.
