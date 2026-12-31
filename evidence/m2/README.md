# M2 evidence map

The [protocol](../../experiments/m2/protocol.md), [exact inputs](../../experiments/m2/README.md),
prompt and [case key](key.json) were hashed in frozen.sha256 before dispatch.
The archives are the supplied bytes. A co-located hash list is a drift check,
not a signed attestation. The producer summary in producer.txt shows tail
excerpts. Full producer logs are in each clean directory.

Each ID directory contains the original context.md, start/ready/verified/done/finish
UTC epoch files, audit.md and output/ with four raw logs, patch and review.
The 78 returned files are pinned in returns.sha256. Temporary paths in logs
are historical. No model conversations, credentials or live host output are
required for reproduction.

|Project|A|B|C|
|---|---|---|---|
|Berth|[r8](r8/output/review.md)|[m3](m3/output/review.md)|[k7](k7/output/review.md)|
|Replaybook|[s6](s6/output/review.md)|[t2](t2/output/review.md)|[n4](n4/output/review.md)|

[results.csv](results.csv) derives elapsed times and dispositions from the
returns. [usage.json](usage.json) contains only selected session counters.
[coordination.json](coordination.json) records coordinator deltas separately.
[assessment.md](assessment.md) is a blinded agent's static evaluation.
[replay-first.txt](replay-first.txt) preserves the interrupted grader attempt.
[replay.txt](replay.txt) records the successful independent replay after
the correction. See [analysis](../../docs/m2-results.md) for scoring and limits.
