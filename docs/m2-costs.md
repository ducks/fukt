# M2 cost and burden

## Preparation

The shared setup took approximately 169 seconds of elapsed coordinator time
from the M2 request at 19:48:16 UTC through input freeze at 19:51:05 UTC.
That includes discovery, writing the protocol, generating a first draft and
rebuilding disposable inputs after clarifying tool lists. It is not a human
labor measurement. The [producer record](../evidence/m2/producer.txt) timed
source selection, export, patch creation and three native executions at about
0.356 s for Berth and 0.060 s for Replaybook. Both were shared by all arms.

The [assembly observations](../evidence/m2/key.json) separately measure
copying the common files, writing the clean handoff and computing any manifest
in one preparation run. They exclude authoring, creating fault cases and
compressing the outer archives. These very short timings are illustrative,
not meaningful differences in operator cost.

|Project|Condition|Files|Uncompressed bytes|Assembly ms|
|---|---|---:|---:|---:|
|Berth|A|8|33,683|0.535|
|Berth|B|9|35,728|0.779|
|Berth|C|10|35,802|0.937|
|Replaybook|A|8|42,784|0.525|
|Replaybook|B|9|44,830|0.928|
|Replaybook|C|10|44,904|0.800|

C adds one file and 74 bytes over B in both projects. Its prose is exactly
the same after concatenation. Neither B nor C needs software from Fukt.
The common verification recipe is specific to the repository. The extra
cost of independently writing and maintaining each style was not measured
because shared authorship was used to control content.

## Inference accounting

[Session counters](../evidence/m2/usage.json) are cumulative runtime telemetry
through each recipient's final answer. Cached input is included in input.
Reasoning tokens are included in output. The same model and effort were
observed in all six sessions. These figures include tool responses and cached
context. They are not a score of useful work.

|Sessions|Input|Cached subset|Output|Total|
|---|---:|---:|---:|---:|
|A|399,868|376,203|4,107|403,975|
|B|417,414|389,825|4,336|421,750|
|C|381,615|352,553|4,193|385,808|
|Six recipients|1,198,897|1,118,581|12,636|1,211,533|
|Blinded agent review|85,132|79,471|590|85,722|
|Recipients and review|1,284,029|1,198,052|13,226|1,297,255|

C used more total tokens on Berth and fewer on Replaybook. It used 29,062
uncached input tokens across both compared with 27,589 for B. A lower total
cannot establish a lower bill.

For transparency, [coordinator counters](../evidence/m2/coordination.json)
use the prior turn's closing sample as the starting offset. The preparation
delta was 2,500,953 tokens, mostly cached. The coordinator delta through
19:54:25 UTC was 8,217,712 including preparation and grader recovery. Adding
recipients and reviewer gives **9,514,967 tokens through analysis** with
9,358,286 cached input. This separately scoped figure excludes subsequent
report writing and final validation. It includes repeated access to long
shared research history and cannot be allocated to the three conditions.
No invoice, price schedule or energy meter was available. Actual monetary
expenditure is unknown, including for the evaluator. No dollar savings are
inferred.

## Maintenance assessment

A control change affects the fault diff, historical result and any expected
failure wording in all three arms. B and C must also renew the hash list
for changed inputs after review. C splits the instructions across two files
where B has one. This costs an additional reference to keep consistent but
need not duplicate content. Both styles require reviewing export scope,
license, archive paths, version assumptions and verification recipes as
projects evolve. No longitudinal upkeep time was observed.

Maintaining a separate Fukt specification would add another version and
owner to reconcile with SDD and repository instructions. That is an inferred
coordination cost. No measured reduction here offsets it. Prefer a small
checklist in an existing skill and retain these experiments as research.
