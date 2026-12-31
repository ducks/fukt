# Reproduce the operator transfer

Run `make transfer` at the Fukt root for offline replay of the frozen inputs,
both recipient patches, both independent positive-price controls and the
follow-up checkpoint substitution. [Protocol](protocol.md) records the primary
comparison. [Findings](../../docs/transfer-results.md) describe deviations.
The native Makefile and patches are executable inputs. Review them first.

To verify the original source selection from an available local Git clone,
run the following at the root. No checkout is necessary.

```sh
git -C ../model-fingerprint archive 023233d56393fb877a0cc5fc4eb4e5fc91db466f \
  LICENSE Makefile README.md pyproject.toml model_fingerprint tests \
  examples/crouton-2026-11-03.json examples/crouton-broad-2026-11-04.json \
  | gzip -n | cmp - packages/cost-coverage/source.tar.gz
```

Git or gzip versions can affect archive bytes. Compare extracted contents
to the pinned paths if they disagree. The producer ran make test from each
of the base, patched and control copies. The [portable README](../../packages/cost-coverage/README.md)
records the exact sequence, expected assertions and tool versions.

## Repeat the session comparison

Create two fresh private directories and give each recipient only its own
input and the text in prompt.txt, substituting the absolute directory for
DIRECTORY. Use no inherited conversations. Start from the Fukt root.

```sh
trial=$(mktemp -d)
p=packages/cost-coverage
mkdir -p "$trial/east/input" "$trial/west/input"
cp -R "$p/HANDOFF.md" "$p/source.tar.gz" "$p/checkpoint.patch" "$p/evidence" "$trial/east/input/"
cp -R "$p/." "$trial/west/input/"
printf '%s\n' "$trial/east" "$trial/west"
```

Do not give recipients the scoring key or previous outputs. Record the
returned files separately. Compare elapsed seconds by subtracting start.txt
from ready.txt and finish.txt. Compare patch bytes, inspect actual edits
and run the native checks independently. Keep any new observations outside
the frozen trial. This is a manual experiment. No runtime calls occur in Make.

## Optional second runtime

The local Ollama comparison uses two separate single-request text prompts.
`python3 experiments/transfer/local-input.py baseline` and the same command
with `package` emit the exact request bodies without making model calls.
An additional `code` argument selects the matched code-only retry. The
requests include common source excerpts and log tails rather than the entire
archive. The package variant also includes its notes, digests and fault patch.
Use only a separately authorized local instance with the model already
installed. Review each response before applying anything in a disposable
copy. Restricted text generation cannot independently verify a test run.

For the first two local requests the answer contained no Python fence.
Only request and response digests, generation metadata and outcome counts
are retained. For the retry, append the response text before its first
closing fence to the prefilled signature in the request. Insert the resulting
method plus a newline immediately above test_metadata_only_never_calls_inference
in a checkpoint copy. The two reviewed snippets in evidence/transfer/local
and their failing outputs are preserved. The replay tests those exact snippets
offline and never submits a prompt.
