# Order 001 · proposed supervised shift

**No grant, reservation or execution.** Request only M-cli first. Jake can authorize that single task for one supervised window starting on explicit handoff, under the constraints below and the [B1 revision 001 limits](policy.md), naming the allowed provider, model and non-overage allowance or human roles. Standing approval is optional. If Jake accepts the direct-render evidence alone, drop the follow-up with a recorded reason. L-test needs separate inclusion and cleared prerequisites.

## Shared controls

The tasks are independent. Run serially to avoid competing scratch and ambiguous ownership. Coordinator records a named investigator and a different fresh verifier before dispatch. Use existing authorized sessions or humans. Claux and llm-mux executables were unavailable. No remote agent, live application provider, sibling write, network fetch, dependency change, publication, ticket edit or new patch. Each role gets its own reviewed offline Git archive, checks the pin and scope and independently records commands, exact input, status, elapsed time, output and uncertainty under a dated local operations report. Preserve the originals. On drift, missing isolation or budget, unsafe inputs, unexpected failure or incomplete evidence, stop with an explicit hold. No retries. Human review is required before any integration.

## 1 · M-cli · Majakka

Pin ducks/majakka `656500bb466fb5c6604c68aca0f1d76b66528d24`. [README lines 125–126](https://github.com/ducks/majakka/blob/656500bb466fb5c6604c68aca0f1d76b66528d24/README.md#L125-L126) send search JSON through stdin. The [prior verification](../research/operations/cycles/M/inspector.log) called render directly. Confirm the user-facing entry point before deciding whether to accept the proposed fix. No Rust binary, browser or live Freenet needed.

* Investigator inspects scripts/directory.py, scripts/test_directory.py and the [existing candidate](../research/operations/cycles/M/change.patch). Confirm its archived digest and applicability. Compare unchanged code with the identical candidate applied only in a second disposable copy. No edits beyond those two patch paths.
* In each copy use Linux and Python 3, fresh absent destinations per case. Send JSON objects with result equal to an empty list and schema successively true, false, 1 and 1.0 through stdin to `python3 scripts/directory.py "$destination"`. Preserve JSON types. Verify original true incorrectly succeeds. Require candidate booleans to exit nonzero with the expected schema error and no output directory. Require both numeric inputs to succeed with identical index.html bytes on both revisions. A generic crash is insufficient.
* Independent verifier starts from the pin and unchanged diff, reconstructs the cases from criteria, checks writes, status, stderr and file comparisons separately. Keep the input/output table and numeric index digests with both dispositions. No additional malformed-content or upstream compatibility claims.
* Estimate five minutes per role, hard limit five each, ten total, one CPU job, 128 MiB scratch per role and two role sessions total. False positives from reused paths or converted booleans invalidate the run. Only the expected invalid-input exits are negative controls.

## 2 · L-test · llm-mux

[Held for cache and space](blocked.md). Estimated 5–10 minutes per role if prepared. Hard limits ten minutes per role, twenty total, two build jobs, 2 GiB scratch per role and two role sessions. Only read-only ticket reconciliation through the focused test below. Risks include cold build overrun and mistaking decoded replacement for an I/O failure.

At ducks/llm-mux `f56698b3993c6faee369b3ecb2619277764a1175`, [src/process.rs](https://github.com/ducks/llm-mux/blob/f56698b3993c6faee369b3ecb2619277764a1175/src/process.rs#L250-L360) contains six direct wait tests. [#64](https://github.com/ducks/llm-mux/issues/64) asks for direct coverage. [#74](https://github.com/ducks/llm-mux/issues/74) requests a portable invalid-byte fixture. Lines 324–340 use octal output and check replacement, consistent with commit b999b32. Both remain open. Source inspection alone cannot show the current tests run successfully.

### Proposed execution after authorization

* Confirm open requests, unchanged clean pin, no overlapping claim, named implementer and independent verifier. Check Linux, POSIX sh, pinned Rust 1.94.1 (listed locally), reviewed build inputs and prepopulated locked dependencies. Check the isolation and capacity limits first. No download, provider call, live workflow, source change or patch.
* Each role independently inspects the relevant tests and build hooks, then extracts a separate reviewed Git archive to disposable local storage. After checking toolchain availability use the focused command below from each copy under the remaining role deadline. Include compiler startup in the allowance. Record stdout, stderr, elapsed time, exit and named test results.
* Require the six direct cases for both streams, stdout only, stderr only, no pipes, invalid UTF-8 and nonzero exit to run and pass in each copy. Inspect the actual octal input and replacement assertion. A zero-test match fails. Do not infer that real read errors or Windows behavior are covered.
* Stop on drift, missing cache, resource concern or any failed check. Keep partial output. No second attempt or fallback edit. Produce one local disposition per ticket with evidence and uncertainties, then return to Jake. No implicit continuation to #75.

```sh
cargo +1.94.1 test --offline --locked -j 2 --bin llm-mux process::tests::test_wait_for_child_output_ -- --test-threads=1
```

This is a proposed command, unexecuted. The [production procedure](../playbooks/production.md) governs dispatch.
