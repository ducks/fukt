"""Offline replay of this specific, reviewed Model Fingerprint experiment."""
import ast
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

PACKAGE = Path("packages/cost-coverage").resolve()
RESULTS = Path("evidence/transfer").resolve()
TEST = "tests/test_core.py"
CORE = "model_fingerprint/core.py"


def require(value, message):
    if not value:
        raise ValueError(message)


def apply(tree, patch):
    subprocess.run(["patch", "-s", "-f", "-F0", "-p1"], input=patch.read_bytes(),
                   cwd=tree, check=True)


def suite(tree, count, failure=None, failures=1):
    env = dict(PATH=os.environ["PATH"], HOME=str(tree.parent), TMPDIR=str(tree.parent),
               PYTHONPYCACHEPREFIX=str(tree.parent / "cache"))
    run = subprocess.run(["make", "test"], cwd=tree, env=env, text=True,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60)
    out = run.stdout
    require(f"Ran {count} tests " in out, out)
    if failure:
        require(run.returncode == 2 and f"FAILED (failures={failures})" in out
                and f"FAIL: {failure}" in out and "AssertionError:" in out, out)
    else:
        require(run.returncode == 0 and "\nOK\n" in out, out)
    print(tree.name, count, "tests", "expected failure " + failure if failure else "passed")
    return out


def methods(tree):
    module = ast.parse((tree / TEST).read_text())
    cls = next(c for c in module.body if isinstance(c, ast.ClassDef)
               and c.name == "FingerprintTests")
    return {m.name for m in cls.body if isinstance(m, ast.FunctionDef)}


def replay(root):
    base = root / "base"
    base.mkdir()
    subprocess.run(["tar", "-xzf", PACKAGE / "source.tar.gz", "-C", base], check=True)
    suite(base, 35)
    checkpoint = shutil.copytree(base, root / "checkpoint")
    apply(checkpoint, PACKAGE / "checkpoint.patch")
    suite(checkpoint, 36)
    zero = shutil.copytree(checkpoint, root / "zero")
    apply(zero, PACKAGE / "zero.patch")
    digest = hashlib.sha256((zero / CORE).read_bytes()).hexdigest()
    require(digest in (PACKAGE / "README.md").read_text(), "unexpected control bytes")
    zero_test = "test_zero_and_missing_cost_have_different_coverage"
    require("AssertionError: 0 != 4" in suite(zero, 36, zero_test), "wrong zero failure")

    for arm in ("east", "west"):
        output = RESULTS / arm / "output"
        require((output / "control.patch").read_bytes() == (PACKAGE / "zero.patch").read_bytes(),
                "control mismatch")
        resume = output / "resume.patch"
        lines = resume.read_text().splitlines()
        require(lines[:2] == ["--- a/" + TEST, "+++ b/" + TEST]
                and not any(s.startswith(("-", "+++")) for s in lines[2:]), "out of scope")
        candidate = shutil.copytree(checkpoint, root / arm)
        apply(candidate, resume)
        added = methods(candidate) - methods(checkpoint)
        require(len(added) == 1, "expected one additional test")
        suite(candidate, 37)
        # Independent sensitivity check, never part of a proposed patch.
        fault = shutil.copytree(candidate, root / (arm + "-drop-paid"))
        path = fault / CORE
        old = "if finite_number(usage.get(key))"
        text = path.read_text()
        require(text.count(old) == 1, "unexpected filter")
        path.write_text(text.replace(old, old + " and (key != 'cost' or usage[key] == 0)"))
        suite(fault, 37, added.pop())

    # Reproduce the two reviewed local-model failures without calling a model.
    for arm in ("baseline-code", "package-code"):
        proposal = shutil.copytree(checkpoint, root / arm)
        snippet = (RESULTS / "local" / (arm + ".txt")).read_text()
        target = proposal / TEST
        marker = "    def test_metadata_only_never_calls_inference"
        target.write_text(target.read_text().replace(marker, snippet + "\n" + marker))
        result = suite(proposal, 37, "test_mixed_cost_coverage", failures=3)
        require("AssertionError: 0.5 != 0.125" in result, "wrong local model failure")

    # Secondary experiment. Both the count and original failure survive this loss.
    changed = shutil.copytree(PACKAGE, root / "changed")
    patch = changed / "checkpoint.patch"
    patch.write_text(patch.read_text().replace("[(0, 4), (None, 0)]", "[(0, 4)]"))
    check = subprocess.run(["sha256sum", "-c", "SHA256SUMS"], cwd=changed, text=True,
                           capture_output=True, env=dict(PATH=os.environ["PATH"], LC_ALL="C"))
    require(check.returncode == 1 and "checkpoint.patch: FAILED" in check.stdout, check.stdout)
    print("substituted checkpoint rejected by SHA256SUMS")
    # Deliberately exercise this known synthetic fault in a separate lab copy.
    drift = shutil.copytree(base, root / "drift")
    apply(drift, patch)
    suite(drift, 36)
    apply(drift, PACKAGE / "zero.patch")
    require("AssertionError: 0 != 4" in suite(drift, 36, zero_test), "wrong drift failure")


if __name__ == "__main__":
    subprocess.run(["sha256sum", "--quiet", "-c", "SHA256SUMS"], cwd=PACKAGE, check=True)
    with tempfile.TemporaryDirectory() as tmp:
        replay(Path(tmp))
