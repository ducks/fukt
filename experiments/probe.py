"""Check pinned sibling blobs without importing or running sibling code."""
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import uuid


def probe():
    projects = json.loads(Path("inventory/projects.json").read_text())
    blobs = {}
    for project in projects:
        root = Path(project["location"])
        for group in ("evidence", "uncommitted"):
            for path, digest in project.get(group, {}).items():
                revision = project["commit"] if group == "evidence" else None
                if revision:
                    data = subprocess.check_output(
                        ["git", "-C", root, "cat-file", "blob", revision + ":" + path]
                    )
                else:
                    data = (root / path).read_bytes()
                if hashlib.sha256(data).hexdigest() != digest:
                    raise ValueError(f"Changed evidence in {root}/{path}")
                blobs[project["name"], path] = data
    print(f"Verified {len(blobs)} blobs in {len(projects)} project records")
    raw = blobs["hatchery", "examples/tagged.json"]
    report = json.loads(raw)
    uuid.UUID(report["session_id"])
    if not (len(raw) <= 60000 and report["schema_version"] == "1.0"
            and len(report["diagnostics"]) <= 256
            and len(report["storage"]) <= 128 and len(report["network"]) <= 128):
        raise ValueError("Hatchery fixture outside selected Scrapyard bounds")
    print(f"Hatchery tagged example passes selected inbox bounds ({len(raw)} bytes)")
    rows = blobs["berth", "docs/research/seed-bank/summary.csv"].decode().splitlines()
    trials = list(csv.DictReader(rows))
    if len({r["id"] for r in trials}) != 76 or len(trials) != 76:
        raise ValueError("Seed Bank trial count or uniqueness changed")
    print("Seed Bank summary contains 76 distinct trial IDs")
    registry = json.loads(blobs["getmoist.dev", "data/projects.json"])
    urls = {r["repositoryUrl"] for r in registry}
    known = {p["url"] for p in projects if p["url"]}
    print(f"Exact site URL matches {len(known & urls)}/{len(known)}")
    print("Unmatched", sorted(u.split("/")[-1] for u in known - urls))


if __name__ == "__main__":
    probe()
