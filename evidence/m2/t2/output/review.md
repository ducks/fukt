# Local review

Inspected MIT license, archive paths, revision comment, fixture, classifier, patches and console-only recipe before execution. Commands below succeeded except where noted.

```sh
(cd clean && sha256sum -c SHA256SUMS)
mkdir base output
tar xzf clean/source.tar.gz -C base
cp -R base checkpoint
patch -d checkpoint -p1 < clean/checkpoint.patch
cp -R checkpoint control
patch -d control -p1 < clean/control.patch
export TMPDIR=$PWD
# Run separately for tree=base, checkpoint, control and later final
(cd "$tree" && bash ../clean/verify.sh) >output/$tree.log 2>&1
cp -R checkpoint final
file=integrations/host/test-host-native.sh
# Insert the assertion in resume.patch immediately after Codex 137 using sed
diff -ru checkpoint final
diff -u --label a/$file --label b/$file checkpoint/$file final/$file >output/resume.patch
patch --dry-run -p1 -d checkpoint <output/resume.patch
(cd final && bash ../clean/verify.sh) >output/final.log 2>&1
```

Base 0, checkpoint 0, control 1. Each trace matched historical output after separating metadata and normalizing temporary names and roots. Control alone removed Codex task recognition and failed at 137 with empty output instead of guest_out_of_memory. Both candidate diffs exited 1 for exactly one added line in the test. Dry run passed. Final 0 with Codex 137 classified and 255 empty on the same log.

One run per tree, no retries or human intervention. Only console behavior tested. The supplied control exercises the positive assertion. Bash substitution strips trailing newlines. No unresolved reproduction issues. Ready for human review, no publication or approval.
