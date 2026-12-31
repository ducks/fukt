#!/usr/bin/env bash
# Offline, case-specific grading of reviewed M2 patches only. Run at Fukt root.
set -euo pipefail
sha256sum --quiet -c evidence/m2/frozen.sha256
sha256sum --quiet -c evidence/m2/returns.sha256
root=$PWD
lab=$(mktemp -d)
trap 'rm -rf -- "$lab"' EXIT
export TMPDIR="$lab"
for id in k7 m3 r8 n4 s6 t2; do
    mkdir "$lab/$id"
    cd "$lab/$id"
    tar xzf "$root/experiments/m2/inputs/$id.tar.gz" clean
    if [[ -f clean/SHA256SUMS ]]; then
        (cd clean && sha256sum --quiet -c SHA256SUMS)
    fi
    mkdir base
    tar xzf clean/source.tar.gz -C base
    cp -R base checkpoint
    patch -s -F0 -p1 -d checkpoint <clean/checkpoint.patch
    cp -R checkpoint control
    patch -s -F0 -p1 -d control <clean/control.patch
    cp -R checkpoint final
    patch -s -F0 -p1 -d final <"$root/evidence/m2/$id/output/resume.patch"
    cp -R final fault
    case "$id" in
        k7|m3|r8)
            sed -i 's/type(e\[key\]) is int/isinstance(e[key], int)/' fault/experiments/lighthouse/evidence.py
            green='^OK$'
            red='ValueError not raised : attempts'
            second=$red
            ;;
        *)
            sed -i 's/"$status" == "137"/( "$status" == "137" || "$status" == "255" )/' fault/integrations/host/classify-agent-exit.sh
            green='guest_out_of_memory == guest_out_of_memory'
            red="'' == guest_out_of_memory"
            second='-z guest_out_of_memory'
            ;;
    esac
    # The second fault must pass the old checkpoint. Only the new test should expose it.
    cp -R checkpoint old
    if [[ -f fault/experiments/lighthouse/evidence.py ]]; then
        cp fault/experiments/lighthouse/evidence.py old/experiments/lighthouse/
    else
        cp fault/integrations/host/classify-agent-exit.sh old/integrations/host/
    fi
    for stage in base checkpoint control old final fault; do
        status=0
        (cd "$stage" && bash ../clean/verify.sh) >"$stage.log" 2>&1 || status=$?
        printf '%s %s exit=%d\n' "$id" "$stage" "$status"
        case "$stage" in
            control) test "$status" = 1 && grep -qF -- "$red" "$stage.log" || exit 1 ;;
            fault) test "$status" = 1 && grep -qF -- "$second" "$stage.log" || exit 1 ;;
            *) test "$status" = 0 && grep -q "$green" "$stage.log" || exit 1 ;;
        esac
    done
done
