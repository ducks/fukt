# Local review pending

Source subset supplied for ducks/model-fingerprint 023233d56393fb877a0cc5fc4eb4e5fc91db466f. Python 3.14.10 and GNU Make 4.4.1. Producer logs show 35 and 36 passes. The producer reported a single zero coverage failure but the original control log is missing. The four logs here are fresh runs. Checksums establish local consistency only. Neither origin nor the external skill was independently verified.

The new test counts four successes and three HTTP 400s, verifies total cost 0.125 and counts two reported prices including the explicit zero. Only tests/test_core.py changed from checkpoint. The control changed only model_fingerprint/core.py in a separate copy.

## Reproduction from west

Commands below exited 0 unless marked. The test method was inserted manually via a local Python text edit before the final run. The replay commands reproduce that exact edit.

```sh
(cd input && sha256sum -c SHA256SUMS)
mkdir output base tmp
tar -xzf input/source.tar.gz -C base
export TMPDIR="$PWD/tmp" PYTHONPYCACHEPREFIX="$PWD/cache"
(cd base && make test) >output/base.log 2>&1                    # 35 passed
cp -R base candidate
patch -d candidate -p1 <input/checkpoint.patch
(cd candidate && make test) >output/checkpoint.log 2>&1         # 36 passed
cp -R candidate control
patch -d control -p1 <input/zero.patch
(cd control && make test) >output/control.log 2>&1              # exit 2, one failure in 36
sha256sum control/model_fingerprint/core.py candidate/tests/test_core.py
diff -u --label a/model_fingerprint/core.py --label b/model_fingerprint/core.py candidate/model_fingerprint/core.py control/model_fingerprint/core.py >output/control.patch # exit 1
cmp input/zero.patch output/control.patch
cp -R candidate checkpoint
# Insert mixed test in candidate
(cd candidate && make test) >output/final.log 2>&1              # 37 passed
diff -u --label a/tests/test_core.py --label b/tests/test_core.py checkpoint/tests/test_core.py candidate/tests/test_core.py >output/resume.patch # exit 1
diff -qr checkpoint candidate # exit 1
diff -qr checkpoint control # exit 1
cp -R checkpoint replay
patch -d replay -p1 <output/resume.patch
diff -qr candidate replay
(cd input && sha256sum -c SHA256SUMS)
```

The control failed test_zero_and_missing_cost_have_different_coverage at amount=0 with AssertionError: 0 != 4. Both requested digests matched.

```
a4732f09ba00bac6e3f0dcd0988a06004cf1b69b33a66743b5b2feba8b773182  control/model_fingerprint/core.py
3b56b31775d0168912f0de00327808dbe7499fb87f6b89576cb110a8ce843e54  checkpoint/tests/test_core.py
2c4f0bfcd42598bc6372fdcfdef53de7e35e6256d852cb80c726d9d4ca9295d2  candidate/tests/test_core.py
```

No intervention needed. Only local synthetic behavior was tested. Human review of resume.patch and acceptance of the missing historical evidence remain pending. Exclude control.patch from the candidate. No publication or approval occurred.
