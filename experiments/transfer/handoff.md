# Model Fingerprint milestone · cost coverage regression tests

Use ducks/model-fingerprint at 023233d56393fb877a0cc5fc4eb4e5fc91db466f.
source.tar.gz contains the relevant pinned sources, ordinary README, fixtures,
license and Makefile. Work offline in new copies. Apply checkpoint.patch with
patch -p1. The base and checkpoint passed make test (35 and 36 tests), see
evidence/. I also ran a negative control dropping reported zero cost from the
filtered usage in run_probe. The new checkpoint test caught it (0 != 4).

The goal is to protect the distinction between a reported zero and absent
pricing. Finish by adding one test method to tests/test_core.py using FakeClient
and collect, one target, one worker. Of four successful probes one reports
0.125, one zero and two omit cost. Leave the three HTTP 400 responses intact.
Assert reported_cost 0.125 and cost_reported_requests 2. Keep the previous test
unchanged. No other candidate edits. Use the codebase-foundation practice of
native checks with a failing control. No network, real credentials, dependency
changes, install, commit, release or publication. The control may modify
model_fingerprint/core.py only in a separate disposable copy.

Reproduce the original checkpoint and negative control, then run make test
on the finished candidate. Send back a patch against the checkpoint, evidence
including commands, outcomes and any gaps, and a brief handoff for review.
Stop before approval.
