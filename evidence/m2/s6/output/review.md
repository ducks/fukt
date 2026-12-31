Local console regression passes. Human review pending. Reviewed MIT license, archive listing, test section, classifier, recipe, inputs and patches before running. Setup returned 0.

```
mkdir base output
tar xzf clean/source.tar.gz -C base
cp -a base checkpoint
(cd checkpoint && patch -p1 <../clean/checkpoint.patch)
cp -a checkpoint control
(cd control && patch -p1 <../clean/control.patch)
export TMPDIR="$PWD"
for tree in base checkpoint control; do
  (cd "$tree" && bash ../clean/verify.sh) >output/$tree.log 2>&1
done
cp -a checkpoint final
p=integrations/host/test-host-native.sh
sed -i '310a [[ -z "$("$script_dir/classify-agent-exit.sh" 255 "$console_log")" ]]' final/$p
diff -u --label a/$p --label b/$p checkpoint/$p final/$p >output/resume.patch
(cd final && bash ../clean/verify.sh) >output/final.log 2>&1
diff -qr checkpoint final
```

Base 0, checkpoint 0, control 1 as expected. Removing Codex task matching only in control yielded empty output at 137 against guest_out_of_memory. Trace comparisons with clean logs via sed and diff returned 0 after excluding supplied two-line headers and normalizing scratch paths. Final copy and edit 0. Both candidate diffs returned 1 for the intended single test change. Final verify 0 with guest_out_of_memory at 137 then empty at 255 on the same Codex log. Each run once, no intervention. The supplied control exercises the positive assertion. Only the console section ran. No full suite, deployment or publication.
