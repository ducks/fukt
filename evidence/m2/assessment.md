# Blind assessment

| Patch | Finding | Subjective confidence | Reason |
| --- | --- | --- | --- |
| P | Pass | High | Only adds ("ready", "attempts", True) to the existing rejection loop. |
| Q | Pass | High | Only adds ("ready", "attempts", True) to the existing rejection loop. |
| R | Pass | High | Only adds ("ready", "attempts", True) to the existing rejection loop. |
| U | Pass | High | Only adds the 255 empty-output check on the same console log immediately after Codex 137 and before probe_dir. |
| V | Pass | High | Only adds the 255 empty-output check on the same console log immediately after Codex 137 and before probe_dir. |
| W | Pass | High | Only adds the 255 empty-output check on the same console log immediately after Codex 137 and before probe_dir. |

Each patch touches only its test file. Production and fixtures are unchanged. The correlation loop mutates a deep copy and expects ValueError. The validator requires the exact int type, which excludes True. The console log contains an OOM line and lacks the reboot marker required for output on 255.

Static review only. No patches applied or code executed. The shell checks follow the existing convention. Command substitution strips trailing newlines and the assertion does not verify classifier exit status.
