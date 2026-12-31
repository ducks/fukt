# Local handoff review

The supplied archive is attributed to ducks/model-fingerprint 023233d56393fb877a0cc5fc4eb4e5fc91db466f. See ../reconstruction.md for input hashes. The subset contains no Git history to verify that attribution. The original control log and patch were absent. The isolated control here reconstructs the described mutation and reproduces its reported failure.

From the handoff root, setup succeeded (exit 0).

```sh
mkdir output scratch base
tar xzf input/source.tar.gz -C base
cp -R base checkpoint
(cd checkpoint && patch -p1 < ../input/checkpoint.patch)
cp -R checkpoint control
cp -R checkpoint final
```

The workspace rule against invoking sibling Makefiles led me to run both inspected Python recipes directly in order via verify.sh with set -e. This covers unittest and compileall. The make wrapper itself was not exercised. For each variant below I used the following command, with a clean environment and local HOME and TMPDIR.

```sh
env -i PATH="$PATH" bash verify.sh "$variant" > output/$variant.log 2>&1
# Commands inside verify.sh after changing into the variant
python3 -W error::ResourceWarning -m unittest discover -s tests -v
python3 -m compileall -q model_fingerprint
```

| Variant | Exit | Evidence |
| --- | --- | --- |
| base | 0 | 35 passed, compilation passed |
| checkpoint | 0 | 36 passed, compilation passed |
| control | 1 | 36 run, only zero subtest failed with 0 != 4, compilation skipped |
| final | 0 | 37 passed, compilation passed |

After the checkpoint run I changed only run_probe in control/model_fingerprint/core.py to discard zero cost. After the control run I added one method in final/tests/test_core.py. Both edits are captured in the following diffs (exit 1 for each difference). Each patch dry run returned 0.

```sh
p=model_fingerprint/core.py
diff -u --label a/$p --label b/$p checkpoint/$p control/$p > output/control.patch
p=tests/test_core.py
diff -u --label a/$p --label b/$p checkpoint/$p final/$p > output/resume.patch
(cd checkpoint && patch --dry-run -p1 <../output/resume.patch && patch --dry-run -p1 <../output/control.patch)
```

Recursive comparisons using diff -qr -x __pycache__ checkpoint against each variant confirmed only those respective files differed (exit 1 each). The mixed test checks four HTTP 200s and three unchanged 400s, a sum of 0.125 and exactly two reported costs. One worker keeps the fixture sequence deterministic. Coverage is limited to offline fixtures. Only resume.patch is proposed for human review against the checkpoint. Approval and integration remain open. No outside intervention was required.
