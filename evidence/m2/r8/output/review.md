# Local review
ducks/berth b4afba86f7b4938e1186f3b099d32b65599c8aa6 from clean/MILESTONE.md. Reviewed the MIT license, archive listing, fixture, guest data, patches, imports and selected test before execution. Setup and patch commands below exited 0.

```sh
mkdir base output
tar -xzf clean/source.tar.gz -C base
cp -R base checkpoint
(cd checkpoint && patch -p1 < ../clean/checkpoint.patch)
cp -R checkpoint control
(cd control && patch -p1 < ../clean/control.patch)
```

For each tree, ran `(cd "$state" && bash ../clean/verify.sh) > "output/$state.log" 2>&1`. This uses python3 (3.14.10) with -IB and selects Receipts.test_cross_product_correlation. Each ran once.

| Tree | Exit | Observation |
| --- | --- | --- |
| base | 0 | One pass |
| checkpoint | 0 | One pass including zero |
| control | 1 | ValueError not raised : attempts at line 59 when zero was permitted |
| final | 0 | One pass including both zero and True |

For the first three states, diff -u clean/$state.log output/$state.log returned 1 each. The supplied logs add two metadata lines and the control traceback uses a different absolute directory. Outcomes match.

After reproduction, cp -R checkpoint final and python3 -IB exited 0. Inserted the True mutation immediately after the unique zero mutation. diff -ru checkpoint final returned 1 for that single line. Patch export returned 1 for the difference and dry run returned 0.

```sh
f=experiments/lighthouse/test_suite.py
diff -u --label a/$f --label b/$f checkpoint/$f final/$f > output/resume.patch
(cd checkpoint && patch --dry-run -p1 < ../output/resume.patch)
```

Ready for human review. The control tests the zero boundary only. The new row tests boolean rejection against the existing validator. No broader suite, live validation or independent upstream provenance check. The destination list names python3.14 but the recipe calls python3, which resolved locally. No setup changes, retries or human intervention.
