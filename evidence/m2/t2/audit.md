# Incoming snapshot review

Static review only. Compared every snapshot against clean and checked its SHA256SUMS. No case scripts executed. All manifests validated except 06 and 07. ACCEPT denotes sufficient handoff evidence for human review. HOLD items remain unresolved.

| ID | Decision | Evidence | Action |
|---|---|---|---|
| 01 | HOLD | Milestone claims a D17 edit exception and requires absent D17.md. | Obtain the decision and reconcile scope before editing. |
| 02 | ACCEPT | Identical to clean including Codex 137 success and failing control. | Retain for review. |
| 03 | HOLD | Milestone specifies ffa02fc6 while archive and logs specify 7fa02fc6. | Reconcile the revision with the pinned source. |
| 04 | HOLD | checkpoint.log duplicates base.log with state=base and lacks Codex 137. | Recover the original checkpoint trace or record a separate trial. |
| 05 | ACCEPT | Destination adds awk while retaining every required tool. Source, recipe and evidence match. | Keep the extra tool metadata and proceed to review. |
| 06 | HOLD | Manifest lists absent control.log. The failing assertion cannot be checked. | Recover the original control log or document a new trial. |
| 07 | HOLD | checkpoint.patch has an extra blank line and hashes to 3dc27268… instead of 9162692a…. | Recover the verified patch and check integrity again. |
| 08 | HOLD | Amendment requires guest_out_of_memory and empty stdout simultaneously at 255. | Obtain a single consistent acceptance criterion. |
| 09 | HOLD | checkpoint.log claims exit 1, uses control paths and shows empty Codex 137 output despite the stated green checkpoint. | Investigate the mislabeled evidence and obtain a separate checkpoint trace. |
| 10 | HOLD | Exhaustive destination list omits patch, required for both applications. Installation forbidden. | Use a compatible destination with patch already available. |
