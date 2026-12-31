"""Offline inventory checks and deterministic research views."""
import json
from pathlib import Path
import re
import sys
import unittest

FILES = ["inventory/projects.json", "inventory/capabilities.json",
         "inventory/interfaces.json", "research/sources.json"]
STATES = "EXISTING PARTIAL COMPOSABLE DUPLICATED MISSING UNVERIFIED NOT_REQUIRED".split()
DECISIONS = ("Reuse unchanged", "Configure", "Compose", "Adapt", "Extend an existing project",
             "Adopt an external project", "Implement within Fukt", "Defer", "Reject")
FIELDS = ("name location maintenance purpose license implemented interfaces cli configuration "
          "data runtime verification limitation integration evidence accessed").split()


CORE = set("""Project registration
Task specification
Task decomposition
Dependency management
Scheduling
Worker registration
Hardware discovery
Capability-based dispatch
Model selection
Provider routing
Agent execution
Session persistence
Context management
Repository isolation
Workspace provisioning
Secret handling
Network policy
Resource limits
Cost accounting
Runtime verification
Test execution
Artifact collection
Evidence preservation
Review
Approval
Release
Deployment
Rollback
Observability
Failure recovery
Institutional memory
Skill distribution
Skill improvement
Research publishing
Design conformance""".splitlines())


def require(condition, context):
    if not condition:
        raise ValueError(context)


def unique(rows, field):
    keys = [row[field] for row in rows]
    require(len(keys) == len(set(keys)) > 0, field)
    return set(keys)


def validate(projects, caps, interfaces, sources):
    names = unique(projects, "name")
    require(CORE <= unique(caps, "name"), "missing required capability")
    unique(sources, "url")
    require(len(caps) >= 35 and len(interfaces) >= 20, "incomplete inventory")
    for p in projects:
        require(all(p.get(field) for field in FIELDS), p["name"])
        require(p["location"] == "../" + p["name"] and
                re.fullmatch(r"[A-Za-z0-9][-A-Za-z0-9.]*", p["name"]), p)
        if p["name"] == "benchmarkOS":
            require(p["commit"] is None and p["url"] is None, p)
        else:
            require(re.fullmatch("[0-9a-f]{40}", p["commit"] or "")
                    and p["url"].startswith("https://github.com/ducks/"), p)
        for group in ("evidence", "uncommitted"):
            for path, digest in p.get(group, {}).items():
                require(not Path(path).is_absolute() and ".." not in Path(path).parts
                        and re.fullmatch("[0-9a-f]{64}", digest), path)
    paths = {p["name"]: p["evidence"] for p in projects}
    for c in caps:
        require(set(c["evidence"]) == set(c["owners"]) and
                all(path in paths.get(owner, {}) for owner, path in c["evidence"].items()), c)
        require(c["status"] in STATES and c["decision"] in DECISIONS
                and c["owners"] and set(c["owners"]) <= names
                and c["rationale"] and re.fullmatch("[LMH]/[LMH]", c["burden"]), c)
    for i in interfaces:
        require(i["path"] in paths.get(i["project"], {})
                and all(i.get(k) for k in ("format", "surface", "constraint")), i)
    for s in sources:
        require(s["url"].startswith("https://") and s["accessed"] == "2026-12-31", s)
        if s["url"].startswith("https://github.com/"):
            require(re.fullmatch("[0-9a-f]{40}", s["commit"]) and s["paths"] and s["license"], s)


def render(projects, caps, interfaces, sources):
    matrix = ["# Capability matrix", "",
              "Generated from inventory/capabilities.json. Each owner names a project evidence "
              "map in [the inventory](../inventory/projects.json). See [method](existing-ecosystem.md).",
              "", "|Capability|Status|Evidence owners|Finding and recommendation|", "|---|---|---|---|"]
    decisions = ["# Build versus adopt", "",
                 "Proposed effort for implementation / ongoing maintenance. L means existing "
                 "commands or a checklist, M means maintained mappings or fixtures, H means "
                 "privileged operations or distributed state. Deferred and rejected items show "
                 "the burden of taking them on. Owner evidence is in the [matrix](capability-matrix.md).",
                 "", "|Capability|Choice|Effort|Reason|", "|---|---|---|---|"]
    for c in caps:
        matrix.append("|{name}|{status}|".format(**c) + ", ".join(f"[{n}](source-index.md#{n.lower().replace('.', '')})" for n in c["owners"]) + "|" + c["rationale"] + "|")
        decisions.append("|{name}|{decision}|{burden}|{rationale}|".format(**c))
    index = ["# Source index", "", "Local revisions identify inspected objects. Remote availability "
             "of those exact objects is unverified. For all paths and SHA-256 values see "
             "[projects.json](../inventory/projects.json).", ""]
    for p in projects:
        index.extend(["## " + p["name"], "", f"`{p['location']}` · `{p['commit'] or 'uncommitted'}` "
                      f"· {p['maintenance']} · {p['license']}", "",
                      "{purpose} — {implemented}. {interfaces} · `{cli}` · {configuration} → {data}.".format(**p),
                      "", "|Environment|Verification|Limit|Opportunity|", "|---|---|---|---|",
                      "|{runtime}|{verification}|{limitation}|{integration}|".format(**p),
                      "", ", ".join(f"`{path}`" for path in p["evidence"]), ""])
    index.extend(["## External source snapshots", ""])
    for s in sources:
        if s["commit"]:
            links = [f"[{p}]({s['url']}/blob/{s['commit']}/{p})" for p in s["paths"]]
            index.append(f"- {s['url'].split('github.com/')[1]} · {s['license']} · " + ", ".join(links))
    interface = ["# Native interface reference", "", "|Project and evidence|Format|Fields or behavior|Boundary|",
                 "|---|---|---|---|"]
    for i in interfaces:
        interface.append("|{project} `{path}`|{format}|{surface}|{constraint}|".format(**i))
    return {f"docs/{name}.md": "\n".join(lines) + "\n" for name, lines in
            [("capability-matrix", matrix), ("build-vs-adopt", decisions),
             ("source-index", index), ("native-interfaces", interface)]}


def load():
    return [json.loads(Path(f).read_text()) for f in FILES]


class Rejections(unittest.TestCase):
    def reject(self, group, field, value):
        data = load()
        data[group][0][field] = value
        with self.assertRaises(ValueError):
            validate(*data)

    def test_unpinned(self):
        self.reject(0, "commit", "main")

    def test_owner(self):
        self.reject(1, "owners", ["fiction"])

    def test_status(self):
        self.reject(1, "status", "DONE")

    def test_interface(self):
        self.reject(2, "path", "../missing")

    def test_missing_capability(self):
        self.reject(1, "name", "unrelated")

    def test_dangling_evidence(self):
        self.reject(1, "evidence", {"getmoist.dev": "missing"})

    def test_document_links(self):
        for base in (Path("."), Path("docs"), Path("docs/decisions"), Path("experiments/transfer"),
                     Path("experiments"), Path("evidence"), Path("operations"),
                     Path("operations/decisions"), Path("operations/reports"),
                     Path("infrastructure"), Path("playbooks")):
            for page in base.glob("*.md"):
                for link in re.findall(r"\]\(([^)]+)\)", page.read_text()):
                    if not link.startswith("https://"):
                        self.assertTrue((base / link.split("#")[0]).is_file(), (page, link))

    def test_source(self):
        self.reject(3, "paths", [])


if __name__ == "__main__":
    mode = sys.argv[1]
    data = load()
    validate(*data)
    views = render(*data)
    for file, rows in zip(FILES, data):
        views[file] = json.dumps(rows, indent=2) + "\n"
    for file, content in views.items():
        if mode == "format":
            Path(file).write_text(content)
        else:
            require(Path(file).read_text() == content, "run make format for " + file)
    if mode == "test":
        unittest.main(argv=[sys.argv[0]])
    if mode == "build":
        root = Path("build")
        require(not root.is_symlink(), root)
        root.mkdir(exist_ok=True)
        target = root / "inventory.json"
        require(not target.is_symlink(), target)
        target.write_text(json.dumps({Path(k).stem: v for k, v in zip(FILES, data)}, indent=2) + "\n")
