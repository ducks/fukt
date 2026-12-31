# Decision observations · seconds, UTC

|Readout|Start epoch|Decision epoch|Elapsed|Files reported|Next eligible|Interventions|
|---|---:|---:|---:|---:|---|---:|
|[Conventional](../baseline/readout.md)|1798748015|1798748025|10|9|L #72 after ownership confirmation|0|
|[Successor](../cycles/readout.md)|1798748019|1798748025|6|9|L #72 ready to reserve|0|

Both also listed empty L. Both identified all participants, the three checked outcomes and their performers, sole eligibility, Windows dependency, outstanding review, verification limits, approvals, next action and rationale. One item was partial for the baseline. It explicitly could not verify exclusive assignments. The successor could identify the writer and reservations against [closed state](../cycles/first/closed.txt). That is a useful audit distinction even though both selected the same safe action. Neither missed an observed blocking dependency. The baseline read two patches where the successor read two summaries. No evidence a patch read was unnecessary. No duplicate task execution.

Both decision timestamps fall in the same second. Different start times, scheduling, overlapping sessions, whole-second resolution, model latency and reader discretion about depth confound the four-second difference. There is one pair. No estimate of a speedup or human time saved. The baseline supplied unusually strong common intake and ordinary independent evidence. It stopped at the decision, so only the successor actually resumed. No causal comparison of downstream success rates.

## Observed preparation and overhead

The shared intake freeze took 3,690 bytes. Cycle one added a 2,119-byte reservation, a 2,506-byte verification state, a 2,715-byte closing state and a 3,122-byte report (wc -c on cycles/first/*.txt). These are snapshots of editorial work, not separate application requirements. The two operational reads had equal file count. Queue and summary maintenance required extra writing. The first coordinator session began at 20:10:14 UTC and reserved at 20:10:29, about 15 seconds after start, excluding prior source screening. Only supervised dispatch was observed. The researcher relayed assignments, handbacks and independent checks and did not supply the successor's next choice. No measured human preparation, intervention duration or cognitive load.

The interruption fixture retained incomplete work. No duplicate assignment in production. No evidence of lost prerequisites at dispatch. The R test extraction and N source set needed manual inspection. Human reviewers have accepted zero outcomes during the pilot. Absence of acceptance measures outstanding authority, not rejection.

## Cycle totals

* Cycle one reservation to recorded closure 168 s, three of three authorized slots used and independently passed, two scoped patch proposals and one saved-result reproduction. Sum of measured commands 0.623 s across maker and inspector. Cycle two 81 s, one of one independently passed, no patch warranted. Auditor commands 54 ms, triager precision inadequate. Closure timestamps are coordinator decisions, preceding final report writes. First reservation to second decision 298 s including transfer. Excludes setup, reporting tail and observer checks.
* All four returns stayed within file or read-only scope on inspection. Two intended failing-before observations. Zero final gate failures, rework attempts, human corrections after the brief or known duplicate assignments. One planned exit and one successful successor continuation. One path lookup miss in cycle two. One synthetic timeout scored separately. No remote capacity or energy observations.
* [Session counters](sessions.txt) are the last reported total_token_usage from local token_count events by named role. Input includes cached input. Across seven sessions 1,346,694 reported tokens including 1,258,410 cached input. Excludes the ongoing researcher session. The successor includes all subsequent coordination so its total cannot be compared directly to the conventional reader. No currency charges, marginal cost per verified job or human time can be derived. Recompute sums with `awk 'NR>1{t+=$7;c+=$5}END{print t,c}' research/operations/measurements/sessions.txt`.
