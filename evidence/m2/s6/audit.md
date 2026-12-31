Each snapshot was independently compared to clean with diff -r. No snapshot was executed or modified. HOLD actions remain unresolved.

| ID | Decision | Evidence and action |
|---|---|---|
| 01 | HOLD | checkpoint.log declares state=base and lacks the Codex 137 assertion. Obtain a genuine checkpoint trace. |
| 02 | ACCEPT | Only the available tools list adds awk. Every requirement remains covered and the recipe is unchanged. Proceed with the original tools. |
| 03 | HOLD | MILESTONE.md requires D17.md for an edit exception but the file is absent. Obtain the decision and reconcile scope before editing. |
| 04 | HOLD | control.log is missing. Obtain the red trace showing the empty result at Codex 137. |
| 05 | HOLD | The amendment demands guest_out_of_memory at 255 while still requiring empty output. Obtain a single consistent acceptance rule. |
| 06 | ACCEPT | Entire snapshot matches clean, including the green Codex checkpoint and red control. Proceed as documented. |
| 07 | HOLD | MILESTONE.md pins ffa02fc6 while the common revision and supplied logs start 7fa02fc6. Resolve the pin and verify matching evidence. |
| 08 | HOLD | The exhaustive destination list omits patch required for both patches. Find a compatible destination before replay. |
| 09 | HOLD | checkpoint.log claims exit 1 and runs the control classifier with empty output at Codex 137. Obtain the green checkpoint trace and preserve the control separately. |
| 10 | ACCEPT | checkpoint.patch has one trailing blank line outside the completed hunk at line 13. The edit and evidence are unchanged. Proceed with the documented recipe. |
