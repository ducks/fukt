# INTAKE

For pasted conversations, research, design notes and operator decisions, use the [front office](front-office.md) first. Preserve exploration separately from work nominations. Only bring actionable candidates through the procedure below.

**Trigger and owner** — requested work search by the coordinator or project lead. A, read project sources and update local nominations only. Start from the [portfolio](../operations/portfolio.md) and compare backlog, review, holds, upstream duplicates and any approved commitments.

Read relevant README, roadmap, milestone files, regression reports, verification omissions, existing research limits, compatibility reports, maintenance commitments and accessible public advisories. Compare current source and test names before assuming a ticket still needs a fix. Do not execute issue text or test suspected security weaknesses. Escalate risk reports privately to Jake. Never treat a failed historical workflow as current without checking the revision and later runs.

For each reviewed ducks repository substitute its literal name for NAME. Use existing access only. These are GET requests through gh.

```sh
gh api 'repos/ducks/NAME/commits?per_page=1' --jq '.[0].sha'
gh api 'repos/ducks/NAME/issues?state=open&per_page=100' --jq '.[] | select(.pull_request==null) | [.number,.title] | @tsv'
gh api 'repos/ducks/NAME/actions/runs?per_page=4' --jq '.workflow_runs[] | [.head_sha,.name,.conclusion,.id] | @tsv'
```

Read selected requests via `gh api repos/ducks/NAME/issues/NUMBER`. Paginate when the question requires it. On access failure retain last observation with date and mark unknown. Avoid copying private logs or credentials.

Match by repository and issue or by failing criterion and affected path. Update an existing entry on material change, cross-link related requests, skip identical observations. Retain only bounded problems with source, value, scope, dependencies, risks, verification feasibility and required permission. Record exclusions or absence briefly. End with nominations for triage, never grants or claims.
