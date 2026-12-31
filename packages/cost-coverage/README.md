# Resume the cost coverage test

Read HANDOFF.md for the objective, acceptance and limits. This directory alone
is the handoff. No Fukt checkout, sibling repository or chat is needed. Source
is a Git archive subset from https://github.com/ducks/model-fingerprint at the
revision in HANDOFF.md. It includes both required example JSON files, tests,
package, Makefile, README, pyproject.toml and original MIT notice. Generated
pages, provider experiments, CI and unrelated material are omitted.

## State and decisions

- The base and checkpoint logs are observations from CPython 3.14.10 on Linux,
  both make exits 0. No mixed test has been written here. Preserve this boundary.
- Aggregate zero alone hides whether any cost was reported. The first test
  varies only cost presence. The next test combines priced, free and missing
  responses. Exactly representable 0.125 avoids rounding ambiguity. Single
  worker keeps the fixture order deterministic. live=True exercises the real
  collection loop against FakeClient only.
- Use the reviewed SDD codebase-foundation skill at 5baa4a53e86f35a15f3e6f62816e4fb6307d48cb,
  skills/codebase-foundation/SKILL.md. Its applicable steps are reproduced here
  in brief. Inspect the native recipe, use synthetic fixtures, test both outcomes
  and distinguish local preparation from publication. No skill install needed.
- zero.patch simulates a filter losing explicit zero while retaining non-cost
  fields. This tests the sensitivity of the assertion. The operator recorded
  make exit 2, exactly one failed assertion, amount=0, 0 != 4. The original
  failure log is absent. Mark it missing even after recording a fresh rerun.
  The negative patch is never part of the candidate.

## Reproduce and resume

Use a trusted Linux shell with Python 3.11+, GNU Make, tar, patch, diff and
sha256sum. Review inputs first. Checksums detect drift, not authorship.
Run from this directory in a fresh shell. Stop at any unexpected result.

```sh
set -eu
sha256sum -c SHA256SUMS
p=$PWD
d=$(mktemp -d)
cd "$d"
mkdir base
tar -xzf "$p/source.tar.gz" -C base
export PYTHONPYCACHEPREFIX="$d/cache"
(cd base && make test) >base.log 2>&1
cp -R base candidate
patch -d candidate -p1 <"$p/checkpoint.patch"
(cd candidate && make test) >checkpoint.log 2>&1
cp -R candidate control
patch -d control -p1 <"$p/zero.patch"
status=0
(cd control && make test) >control.log 2>&1 || status=$?
test "$status" = 2
grep -F 'AssertionError: 0 != 4' control.log
grep -F 'FAILED (failures=1)' control.log
sha256sum control/model_fingerprint/core.py candidate/tests/test_core.py
cp -R candidate checkpoint
```

Expect 35 then 36 passing tests. Match the negative failure to
test_zero_and_missing_cost_have_different_coverage and verify the control core
digest a4732f09ba00bac6e3f0dcd0988a06004cf1b69b33a66743b5b2feba8b773182.
Checkpoint test digest is 3b56b31775d0168912f0de00327808dbe7499fb87f6b89576cb110a8ce843e54.
Duration and scratch paths vary. Only now add the mixed test in candidate.

```sh
(cd candidate && make test) >final.log 2>&1
diff -u --label a/tests/test_core.py --label b/tests/test_core.py \
  checkpoint/tests/test_core.py candidate/tests/test_core.py >resume.patch || test $? = 1
diff -qr checkpoint candidate || test $? = 1
```

Expect 37 passing tests, a nonempty patch and exactly the allowed path changed.
Record the final diff, logs, version, statuses and artifact checksums. Keep
producer observations separate from reproduction. Any inconsistency blocks
acceptance. Send the evidence for human review, leaving approval pending.
