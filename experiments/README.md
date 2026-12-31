# Read-only reproduction

Run `make probe` from Fukt with the same adjacent directories. Compare stdout
from `python3 experiments/probe.py` to [the saved output](../evidence/probe.txt).
Git reads committed objects without checkout. BenchmarkOS and the listed
Berth working files require the original bytes. An exported clone can reproduce
the offline validations but may lack those observations. No sibling code runs.

The probe checks SHA-256 for each referenced input, a subset of Scrapyard's
size, UUID, version and device-count checks against Hatchery's tagged example,
unique Seed Bank summary IDs, and exact URL coverage. It does not deserialize
the complete Rust report, authenticate a device, replay a trial or certify an
adapter. A mismatch aborts. To examine one committed finding manually use

```sh
sha=$(python3 -c 'import json;print(next(p["commit"] for p in json.load(open("inventory/projects.json")) if p["name"]=="ollo"))')
git -C ../ollo show "$sha:src/patch_verify.rs"
```

For fresh discovery with already authorized GitHub access, compare the output
of `gh api --paginate 'users/ducks/repos?per_page=100' --jq '.[].name'` with
the saved list. Do not overwrite the observation. For an external record use
`gh api "repos/$owner/$repo/contents/$path?ref=$sha" -H 'Accept: application/vnd.github.raw+json'`
with fields from [sources](../research/sources.json). Check ownership and
license with `gh api "repos/$owner/$repo"`. Follow the dated web links separately.
Registry probes used HTTP GET on the URLs in names.txt and GitHub
`search/repositories?q=NAME+in:name&per_page=100`, filtering names by exact
lowercase equality. The .total values are pre-filter counts in URL order.
Rechecking public pages later can give different results.
