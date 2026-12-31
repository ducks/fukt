# Reproduce the local checks

Review [scope and revisions](../../operations/portfolio.md), patches, recipes and source again first. These are untrusted inputs. Linux x86_64, Bash, Git 2.56.1, Python 3.14.10, GNU coreutils, sed and grep were available here. The repository flake checks the study files offline. Sibling objects are required only for manual production replay. Use the Fukt root, Bash and clean scratch space. Stop on a mismatch. Do not run full guest tests.

```bash
set -euo pipefail
base="$PWD/research/operations/cycles"
tmp=$(mktemp -d)
mkdir "$tmp"/{R,N,M}
git -C ../replaybook archive 7fa02fc692345c3e6e9b2c150ea3a9fd5daf9dce integrations/host/{classify-agent-exit,test-host-native}.sh | tar -xC "$tmp/R"
git -C ../majakka archive 656500bb466fb5c6604c68aca0f1d76b66528d24 scripts/{directory,test_directory}.py | tar -xC "$tmp/M"
git -C ../noware archive e97f530c4907f2101bb7ee921e201eefe09aca64 deploy harness/core.py recipes/archive.py scale/prepare.py tests/control.rs workload/src/main.rs | tar -xC "$tmp/N"
for job in R M; do
  (cd "$tmp/$job" && git apply --check "$base/$job/change.patch" && git apply "$base/$job/change.patch")
done
(
  cd "$tmp/R/integrations/host"
  export script_dir="$PWD"
  sed -n '/^console_log=/,/^probe_dir=/{ /^probe_dir=/!p; }' test-host-native.sh >block
  grep -q 'task=codex-helper' block
  timeout 120 bash -eu block
)
(cd "$tmp/M" && timeout 120 python3 scripts/test_directory.py)
(cd "$tmp/N" && timeout 120 python3 -m unittest -v deploy.test_report)
git -C ../llm-mux blame -L 307,312 f56698b3993c6faee369b3ecb2619277764a1175 -- src/process.rs
```

To demonstrate the original failures in separate scratch copies, apply only test paths with git apply --include before running those blocks. Both must exit 1 for the recorded reasons. For N see cycles/N/maker.log for raw selection. Use the interruption README separately. Session outcomes are historical observations. Repeating the decision exercise requires new readers and the frozen first-cycle versions in cycles/first, whose internal paths resolve at their original operations locations.

For future authorized metadata refresh, read open non-PR issues via GET /repos/ducks/{repo}/issues?state=open&per_page=100 and GET /repos/ducks/{repo}/actions/runs?per_page=4 on api.github.com. Keep timestamps and full pins. The initial screen retains short workflow SHAs, conclusions and run IDs and an issue title index only. A newer listing may differ.

For L use the history and target metadata checks in cycles/L. For the local environment screen use `command -v` individually on crontab, systemctl, ssh, claux and llm-mux. Presence on PATH reveals neither service activation nor a remote grant. No installation is needed.
