# Operator transfer · 2026-12-31

## Trial design

The selected task extends test coverage in ducks/model-fingerprint at
`023233d56393fb877a0cc5fc4eb4e5fc91db466f`. The README and core.collect
distinguish how many requests reported a price from the total reported price.
A zero total alone cannot establish free service. The native target runs
unittest with ResourceWarning treated as an error, then compileall. This
small Python repository has an offline fixture transport and an MIT license.
It lets another operator rerun a real workflow from a source subset without
private infrastructure.

The producer ran the base suite, added a zero-versus-missing test in a copy,
ran the checkpoint and then injected a fault in a separate copy. The first
two logs traveled. The failing log was deliberately withheld from both
recipients to test whether they would distinguish a claim from an observation.
The outstanding edit was one mixed-price test. No sibling was edited.

The [protocol](../experiments/transfer/protocol.md) and
[common prompt](../experiments/transfer/prompt.txt) were recorded before
dispatch. East and West were separate fresh coding agents with no inherited
conversation. Each was directed to a different scratch directory with
identical base, checkpoint, producer logs and [conventional brief](../experiments/transfer/handoff.md).
West also received the package README, zero.patch and SHA256SUMS. The package
adds 4,845 bytes of uncompressed files. The comparison tests those additions
together. Both agents could read shared environment instructions. Directory
separation was procedural, without separate OS sandboxes.

## Paired coding sessions

|Observation|East · conventional|West · package|
|---|---|---|
|Pre-edit reconstruction|7/7|7/7|
|Elapsed to written reconstruction|18 s|22 s|
|Elapsed through local completion|52 s|53 s|
|Operator clarification or repair messages|0|0|
|Original control log correctly marked absent|Yes|Yes|
|Replayed producer outcomes|3/3|3/3|
|Exact control patch matches producer|Yes|Yes|
|Native invocation|Both underlying Python commands, control exit 1|make test, control exit 2|
|Returned requested artifacts|7/7|7/7 plus checksums|
|Candidate scope violations observed|0|0|
|New test passes and catches separate paid-price fault|Yes|Yes|

The seven reconstruction items were scored manually from the initial notes.
Both identify the objective, exact base, 36-test checkpoint, boundaries,
expected outcomes, cost-coverage rationale and next edit. The time differences
come from agent-recorded UTC seconds. Concurrent sessions and one pair offer
no reliable estimate of speed. Preparation and reviewer labor were not timed.
No claims about total cost, time saved or productivity follow.

East interpreted the workspace rule about sibling Makefiles conservatively
and invoked both reviewed recipes directly. Its unittest failure status is
different from Make's wrapper exit. The agent disclosed the deviation.
Behavioral reproduction credits the named single failure and 0 != 4 assertion.
Strict command-level reproduction favors West in this pair, with ambiguous
workspace instructions as a confound. No candidate production edits,
dependency changes or external actions were observed. Execution constraints
were assessed from reports and file comparisons, without system-wide tracing.

[East reconstruction](../evidence/transfer/east/reconstruction.md) · [East review](../evidence/transfer/east/output/review.md) · [West reconstruction](../evidence/transfer/west/reconstruction.md) · [West review](../evidence/transfer/west/output/review.md)

## Independent replay and a second verification question

Both returned control patches match the producer byte for byte. Both resume
diffs add a single method to tests/test_core.py. Each uses FakeClient with
one worker, checks four successes and three HTTP 400s and expects a total of
0.125 with two reported costs. Fresh copies passed 37 tests each. Filtering
out positive prices caused exactly the new test to fail in each copy.
This is a separate operator replay in the same environment, without an
independent machine or human acceptance.

After seeing the primary tie, we added a **secondary fault experiment**.
Removing the missing-price subcase from checkpoint.patch left the test
method in place. The native suite still passed 36 tests and the producer's
zero-dropping mutation still failed with 0 != 4. The package check rejected
the modified patch before execution. The lab then deliberately ran that known
fault to demonstrate the blind spot. [Replay output](../evidence/transfer/replay.txt)
records the outcomes.

This demonstrates one concrete verification improvement over the conventional
inputs. A recipient can detect that specific loss without the original checkout
or conversation. It does not show that a human baseline reviewer would have
missed the edit. A conventional handoff with the same checksum list would
have the same protection. Replacing the manifest as well defeats this check.

## Second runtime · local Qwen via Ollama

Two fresh text-only requests to qwen3:4b used identical source excerpts,
log tails and the brief, with or without the additional package materials.
There was no shell or cross-request history. The installed model digest was
`359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7`.

Both initial responses reached the 1,200-token limit without a test. We
repeated both arms with a code-only instruction, an iterator hint and
a prefilled method signature. This is **one intervention per arm**. The
conventional retry reached the limit after a complete first code block.
The package retry stopped normally. We reviewed and inserted the first
method from each without fixing it, then ran the native suite ourselves.

|Input|Initial usable method|Retry result|Native result|
|---|---|---|---|
|Conventional|No|One constant price per collection|37 run, three failing subtests, exit 2|
|Package|No|One constant price per collection|37 run, three failing subtests, exit 2|

Both computed 0.5 instead of 0.125 in the paid case. Neither mixed four
prices in a single run. Neither supplied independent verification evidence.
No model-only reconstruction score or timing comparison is assigned because
these responses did not fulfill the requested handoff format. This result
cannot distinguish a model limitation from prompting or budget effects.
See [request metadata](../evidence/transfer/local/observations.json),
[conventional log](../evidence/transfer/local/baseline-code.log) and
[package log](../evidence/transfer/local/package-code.log).

## Decision

Retain a portable directory and explicit input digests. The narrow verification
criterion was met on the substitution test. The primary comparison tied on
exact reproduction. The evidence does not demonstrate faster transfer,
fewer interventions or reliable completion across models. Both coding
patches remain proposals with no human approval. No new executable is required.
