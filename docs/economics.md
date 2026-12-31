# Return on Inference measurement proposal

No maintenance run was performed. There are no measured savings. Compare
equivalent accepted work over a fixed cohort of authorized tasks, including
those never completed. Freeze the inclusion rules, baseline, observation
window and budget in advance.

Use one row per attempt, linked to a task and parent attempt. Include failed
starts, cancellations, retries, abandoned and unresolved work. Record UTC event
times and monotonic durations. Record human work intervals separately from
queue delay. Record provider, exact model and endpoint, tool and skill revisions,
hardware observations, task type and difficulty band, cache state, verifier
version and outcome. Record an explicit missing reason for each unknown.

|Question|Definition and source requirement|
|---|---|
|Cost per attempt and attempted task|Sum attributable spend for the cohort divided separately by all starts and distinct started tasks. Include retries in both numerators.|
|Cost per verified task and accepted change|Same total divided by distinct tasks satisfying all required checks and separately by distinct accepted change digests. Count each once.|
|First pass and rework|Tasks accepted on first submission / started tasks. Tasks requiring another edit / started tasks. Report abandonment and pending counts separately.|
|Human burden|Union overlapping active minutes per operator across investigation, intervention and review. Sum person-minutes. Record task allocation for shared reviews.|
|Verification and total latency|Verifier end minus start for each run. Submission to terminal decision including queues and retries per task. Show median, tails, sample size and unresolved ages.|
|Escapes and regression|Confirmed attributable post-acceptance defects per accepted change within a fixed follow-up window. Separately count previously passing behaviors broken per retested change and identify the baseline. Exclude immature windows visibly.|
|Reproduction|Independent matches / eligible rerun attempts. Also report attempted / eligible changes so untested work remains visible.|
|Utilization|Busy reserved slot-seconds / authorized available slot-seconds per worker class. Separate wait, blocked and offline time.|
|Energy|Integrate measured watts over elapsed time or difference calibrated cumulative Wh counters. Record meter scope, idle subtraction and shared-load uncertainty.|
|Model and hardware comparisons|Stratify by matched tasks and environment. Randomize order, report dispersion and compare acceptance, failure class, latency and cost separately.|

Zero denominators are undefined. Report currency, invoice period, attribution
coverage and lower bounds when incomplete. Keep invoice actuals, provider-reported
cost, pricing estimates, human time and measured energy in separate columns.
Avoid charging the same provider call twice across wrapper and native logs.
No token, line, PR or agent count measures productivity.

Claux src/cost.rs exposes provider, estimated, mixed, incomplete and unavailable.
Use nullable cost_usd, since total_cost_usd alone can hide unpriced usage.
Replaybook run-claux.sh salvages partial traces and its manifests identify attempts.
llm-mux LedgerRun has duration and failure fields. Noware separates delivery
overhead. None establishes invoice reconciliation, human time, whole-worker
energy or causal defect attribution. Use manual observations until validated.

Keep benchmark cohorts and comparisons in Replaybook. Offer redacted,
source-attributed outcome events to ROI's existing collector only after checking
its event vocabulary. Its normalized activity model cannot infer human
acceptance from pushes. Do not add a second scoring service.

Scrapyard src/observations.rs already supports idle_w, load_w and method.
These can document a power baseline. They do not integrate energy over an
attempt. Hatchery src/benchmark.rs constructs an iperf3 JSON throughput probe,
which requires a separately authorized endpoint. No network benchmark ran.

The separately pinned replaybook-hardware-explorer worktree has a closed
community-result-v1 schema. Its fixture separates model revision, quantization,
backend, context window, sampling, hardware and scenario version. The validator
hashes normalized JSON and limits input to 128 KiB. Use these dimensions
for matched comparisons. A contributor's assertion remains unverified. A
community hardware registration is distinct from a worker grant.
