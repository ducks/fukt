"""Emit the two fixed text-only requests for the optional local model trial."""
import json
from pathlib import Path
import sys
import tarfile

arm = sys.argv[1]
if arm not in ("baseline", "package"):
    raise SystemExit("Expected baseline or package")
root = Path("packages/cost-coverage")
parts = [Path("experiments/transfer/local-prompt.txt").read_text()]
for name in ["HANDOFF.md", "checkpoint.patch", "evidence/base.log", "evidence/checkpoint.log"]:
    text = (root / name).read_text()
    parts.append(name + "\n" + ("\n".join(text.splitlines()[-5:]) if name.endswith(".log") else text))
with tarfile.open(root / "source.tar.gz") as src:
    for name, start, end in [("README.md", 60, 76), ("tests/test_core.py", 1, 37),
                             ("model_fingerprint/core.py", 192, 200),
                             ("model_fingerprint/core.py", 271, 289)]:
        lines = src.extractfile(name).read().decode().splitlines()
        parts.append(name + "\n" + "\n".join(lines[start-1:end]))
if arm == "package":
    for name in ("README.md", "zero.patch", "SHA256SUMS"):
        parts.append(name + "\n" + (root / name).read_text())
messages = [dict(role="user", content="\n\n".join(parts))]
if sys.argv[2:] == ["code"]:
    messages[0]["content"] += (
        "\nFor this code-only retry, omit the handoff summary. Return only the method. "
        "Use a costs iterator for successful calls with a body. /no_think"
    )
    messages.append(dict(role="assistant", content="```python\n    def test_mixed_cost_coverage(self):\n"))
print(json.dumps(dict(model="qwen3:4b", stream=False, think=False,
                      options=dict(temperature=0, seed=7, num_ctx=8192, num_predict=1200),
                      messages=messages)))
