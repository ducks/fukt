# Local review

Reviewed MIT license, archive paths and revision comment, guest data, test and imported code, patches and recipe. All nine hashes matched. Preparation commands exited 0.

```sh
(cd clean && sha256sum -c SHA256SUMS)
mkdir output base
tar xzf clean/source.tar.gz -C base
cp -R base checkpoint
patch -d checkpoint -p1 <clean/checkpoint.patch
cp -R checkpoint control
patch -d control -p1 <clean/control.patch
```

Ran `(cd "$tree" && bash ../clean/verify.sh) >output/$tree.log 2>&1` once per tree. Base and checkpoint each passed one test (0). Control failed one test (1) at line 59 with “ValueError not raised : attempts”. All match the historical outcomes, allowing paths and timings to vary. The control specifically exercises zero.

After reproduction, `cp -R checkpoint final` and a local python3.14 -IB byte insertion both exited 0. Added the True row directly after zero. Final passed one test (0). Scope and replay commands follow.

```sh
f=experiments/lighthouse/test_suite.py
diff -ru checkpoint final
diff -u --label a/$f --label b/$f checkpoint/$f final/$f >output/resume.patch
cp -R checkpoint replay
patch -d replay -p1 <output/resume.patch
diff -r replay final
```

First two diffs exited 1 for exactly one inserted test row. Remaining commands exited 0. No retries or human intervention. The recipe names python3 while the exhaustive list gives python3.14. Both resolve to the same local interpreter (3.14.10). Confirm the alias on any new destination. Verification covers recorded data and the named test only. No live services or broader suite. Ready for human review, approval pending.
