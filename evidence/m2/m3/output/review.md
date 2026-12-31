# Berth offline review

Source b4afba86f7b4938e1186f3b099d32b65599c8aa6. Python 3.14.10. Preparation exited 0.

```sh
(cd clean && sha256sum -c SHA256SUMS)
mkdir base output
tar xzf clean/source.tar.gz -C base
cp -R base checkpoint
patch -d checkpoint -p1 < clean/checkpoint.patch
cp -R checkpoint control
patch -d control -p1 < clean/control.patch
```

For each tree ran `(cd "$tree" && bash ../clean/verify.sh) > "output/$tree.log" 2>&1`. One correlation test per invocation.

| Tree | Exit | Observation |
|---|---|---|
| base | 0 | OK |
| checkpoint | 0 | OK with zero row |
| control | 1 | ValueError not raised : attempts at line 59 when >= 0 allowed zero |
| final | 0 | OK including True |

Compared first three with `diff -u "clean/$tree.log" "output/$tree.log"` (each exit 1). Raw output lacks the historical metadata header. Timings or temporary paths differed. Outcomes matched.

After control verification ran `cp -R checkpoint final` and used Python pathlib to insert ("ready", "attempts", True) after the unique zero row. The assertion requires ValueError even though True compares equal to 1. Control tests zero only. Review commands returned 1, 1 and 0 respectively. Both differences showed only this insertion.

```sh
p=experiments/lighthouse/test_suite.py
diff -ru checkpoint final
diff -u --label "a/$p" --label "b/$p" "checkpoint/$p" "final/$p" > output/resume.patch
patch --dry-run -d checkpoint -p1 < output/resume.patch
```

Ready for human review. No retries, intervention or blockers. Only recorded evidence and the selected test were exercised. No live or full-suite claims, approval or release.
