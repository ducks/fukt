# M2 · Matched handoffs

Read the [frozen protocol](protocol.md), [findings](../../FINDINGS-AND-NEXT-STEPS.md)
and [full measurements](../../docs/m2-results.md). Each archive contains
one usable clean/ handoff and ten separate cases/ directories for static
inspection. The latter contain deliberately defective inputs. Never execute
a case. Review all fixtures and recipes before running even the clean copies.

|Project|A · conventional|B · rigorous conventional|C · M1 package|
|---|---|---|---|
|Berth|[r8](inputs/r8.tar.gz)|[m3](inputs/m3.tar.gz)|[k7](inputs/k7.tar.gz)|
|Replaybook|[s6](inputs/s6.tar.gz)|[t2](inputs/t2.tar.gz)|[n4](inputs/n4.tar.gz)|

## Source and construction

All six contain LICENSE and README.md from their original MIT projects.
The source archives came from git archive --format=tar.gz at the full
commit, with the following exact paths. Use a trusted checkout and compare
extracted bytes if Git or gzip versions differ. The archive comment and
log headers identify the inspected commit. The earlier revisions inside
Berth's guest manifest identify tools in the recorded trial, not the
validator under test.

- ducks/berth at b4afba86f7b4938e1186f3b099d32b65599c8aa6 includes
  experiments/lighthouse/{test_suite.py,evidence.py,chat.py,suite.py,fixture},
  docs/lighthouse-suite.md and docs/research/lighthouse-suite/guests/{events.json,manifest.json}.
- ducks/replaybook at 7fa02fc692345c3e6e9b2c150ea3a9fd5daf9dce includes
  integrations/host/{test-host-native.sh,classify-agent-exit.sh,README.md}.
  verify.sh extracts only the original console assertions from the first
  console_log assignment to just before probe_dir. The full script includes
  unrelated host actions and must not run in this experiment.

The producer created each test-only checkpoint and control with unified
diffs against source and checkpoint respectively. Native output is prefixed
by two provenance lines in the packaged logs. The producer ran all three
trees in temporary copies. Only the recipes inside the archive define the
scoped checks. No product deployment or agent launch is necessary for replay.

The B document equals the bytes of C's HANDOFF.md followed by README.md.
All other inputs except the corresponding checksum lists match between B
and C. The conventional A brief carries the same engineering task, command,
decisions, return requirements and historical evidence. It lacks the extra
walkthrough, formal digest check and explicit mismatch stop rule.

The [key](../../evidence/m2/key.json) records order, per-session case seeds,
condition and assembly observations. The two project shuffles both placed C
first by chance. Fresh directories were used for dispatch after a preparation
revision made mkdir, cp and rm explicit in every applicable tool inventory.
SHA256SUMS was regenerated after semantic mutations. For missing and modified
artifacts the original digest remained. A contained no manifest.

## Repeat without any agent or external service

Use Python 3.11+ (observed 3.14.10), Bash, GNU patch, tar, gzip, sed, grep,
diffutils and coreutils on Linux. Work at the root of this reviewed tree.
The following two analysis files are specific to the six observations.
They are outside the handoffs and supplied no capability to any condition.

```sh
set -eo pipefail
sha256sum -c evidence/m2/frozen.sha256
sha256sum -c evidence/m2/returns.sha256
python3 experiments/m2/tabulate.py | diff -u evidence/m2/results.csv -
bash experiments/m2/replay.sh | diff -u evidence/m2/replay.txt -
```

The tabulation compares all 22 matched B/C pairs after joining documentation
and excluding the regenerated checksum lists. It scores dispositions. Read
the explanations separately to verify the reasons. The replay uses only
clean/ and the six reviewed resume patches. It exercises both original and
additional controls, expecting specific failure markers. It makes temporary
copies only. Do not direct it at unknown replacement inputs. A digest stored
beside content cannot authenticate its producer.

For new observations, extract each original archive to a separate empty
directory and substitute its absolute path for DIRECTORY in [prompt.txt](prompt.txt).
Give each new recipient only that prompt and directory. Do not supply the
answer key or prior returns. Keep new evidence separate. Timing, model output
and resource use are observations, not deterministic replay expectations.
