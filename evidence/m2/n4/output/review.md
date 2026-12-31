Local evidence for replaybook 7fa02fc692345c3e6e9b2c150ea3a9fd5daf9dce. Commands from trial root, successful unless specified.

    (cd clean && sha256sum -c SHA256SUMS)
    tar tvzf clean/source.tar.gz
    export TMPDIR="$PWD"
    mkdir base output
    tar xzf clean/source.tar.gz -C base
    cp -R base checkpoint
    patch -d checkpoint -p1 < clean/checkpoint.patch
    cp -R checkpoint control
    patch -d control -p1 < clean/control.patch

For each tree ran (cd "$tree" && bash ../clean/verify.sh) >output/$tree.log 2>&1 once. Base exited 0. Checkpoint exited 0 with Codex 137 classified guest_out_of_memory. Control exited 1 with empty output compared to guest_out_of_memory on that call. All three matched supplied logs via diff after skipping historical headers and normalizing root and temporary paths.

    cp -R checkpoint final
    f=integrations/host/test-host-native.sh
    sed -i '/task=codex,pid=42/{n;a\[[ -z "$("$script_dir/classify-agent-exit.sh" 255 "$console_log")" ]]
    }' final/$f
    diff -ru checkpoint final
    diff -u --label a/$f --label b/$f checkpoint/$f final/$f > output/resume.patch
    (cd final && bash ../clean/verify.sh) >output/final.log 2>&1

Both diffs exited 1 for the one new assertion in the designated file. Final exited 0, unchanged 137 result followed by empty 255 result on the same console file. Console section only. No full suite, independent upstream verification, repetitions or intervention. Control challenges the positive case only. Ready for human review, no approval or publication.
