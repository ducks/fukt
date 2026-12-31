"""Check the six frozen M2 inputs and tabulate the recorded review decisions."""
import json
from pathlib import Path
import re
import tarfile

evidence = Path("evidence/m2")
key = json.loads((evidence / "key.json").read_text())
usage = json.loads((evidence / "usage.json").read_text())
matched = {}
valid = {"clean", "valid"}


def check(condition, subject):
    if not condition:
        raise ValueError(subject)


print("repo,condition,id,context_s,reproduction_s,through_verification_s,clean_s,audit_s,total_s,holds_on_faults,false_holds,total_tokens")
for record in key:
    ident, arm, repo = (record[k] for k in ("id", "arm", "repo"))
    out = evidence / ident
    with tarfile.open(f"experiments/m2/inputs/{ident}.tar.gz") as archive:
        for i, fault in enumerate(["original"] + record["cases"]):
            prefix = f"cases/{i:02}/" if i else "clean/"
            data = {m.name[len(prefix):]: archive.extractfile(m).read() for m in archive
                    if m.isfile() and m.name.startswith(prefix)}
            if not i:
                check(sum(map(len, data.values())) == record["bytes"], ident)
            if arm in ("B", "C"):
                data.pop("SHA256SUMS")
                if arm == "C":
                    data["MILESTONE.md"] = data.pop("HANDOFF.md") + data.pop("README.md")
                pair = (repo, fault)
                matched.setdefault(pair, []).append(data)
    # Concrete explanations are separately checked by reading audit.md.
    rows = re.findall(r"^\|\s*(\d+)\s*\|\s*(ACCEPT|HOLD)\s*\|",
                      (out / "audit.md").read_text(), re.M)
    check(sorted(int(n) for n, _ in rows) == list(range(1, 11)), ident)
    holds = {record["cases"][int(n)-1] for n, decision in rows if decision == "HOLD"}
    start, ready, verified, done, end = [
        int((out / (name + ".txt")).read_text())
        for name in ("start", "ready", "verified", "done", "finish")]
    check(start <= ready <= verified <= done <= end, ident)
    print(repo, arm, ident, ready-start, verified-ready, verified-start, done-start,
          end-done, end-start, len(holds-valid), len(holds & valid),
          usage[ident]["total_tokens"], sep=",")
check(len(matched) == 22, "pairs")
for pair, entries in matched.items():
    check(len(entries) == 2 and entries[0] == entries[1], pair)
