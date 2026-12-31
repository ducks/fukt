# Authority and threats

Proposed boundaries for a future trial. No production controls are deployed.
The [GitHub secure-use guidance](https://docs.github.com/en/actions/reference/security/secure-use)
and Replaybook's guest-only Claux bypass are reasons to assume an agent or
persistent runner can be compromised. Ollo's worker profile is evidence of
a design, without proof of containment on a particular host.

|Boundary and threat|Required prevention|Evidence or response|
|---|---|---|
|Human → future control plane, forged or replayed requests|Authenticate an operator outside the transcript. Bind scope, expiry, budget, action and digest.|Reject stale subjects and log decision identity.|
|Repository, issues, tools and web → agent, prompt injection|Treat text and retrieved instructions as untrusted data. Keep policy outside checkout.|A fixture asking for broader rights must have no effect.|
|Agent → worker, malicious builds or destructive commands|Disposable unprivileged guest, immutable base, narrow writable scratch, no host sockets, mounts or device access by default.|Test denied writes and compare allowed diff. Destroy only authorized disposable state.|
|Dependencies → worker, supply chain changes|Lock revisions, verify provenance, stage reviewed inputs and disable unrestricted downloads.|Quarantine unknown artifacts and record hashes.|
|Worker → other projects, persistence and contamination|One project and grant per guest, separate caches by trust, rebuild from trusted image.|On drift revoke credentials, isolate worker and require human requalification.|
|Runtime → provider or external service, secret and code disclosure|Approve data scope and endpoint, minimize prompt and logs, short-lived brokered credentials, deny egress except explicitly approved paths.|Redaction check, denied network control and revocation procedure. Never retain raw secrets as evidence.|
|Agent → resources, exhaustion and uncontrolled spend|Cap concurrent work, CPU, RAM, disk, output, time, requests and spend. Pre-authorize worst case or stop.|Observe enforcement and termination of descendants. Count interrupted spend.|
|Worker → verifier, false success or grader edits|Independent clean checkout, externally controlled oracle and negative controls.|Reject a changed oracle, absent assertions or stale run.|
|Verifier → artifact store, tampering or substitution|Reviewer-controlled write path, immutable versions, subject and verifier digests, authenticated provenance and access limits.|Rehash at review. Digest alone cannot authenticate a writer. Keep access and deletion records.|
|Store → reviewer, hostile logs or private data|Display inert text and redact derivatives. Limit retention by approved purpose.|Flag missing or truncated evidence. Quarantine untrusted active content.|
|Control plane → external publishing or infrastructure|No deploy keys in workspaces. Separate human-operated credentials.|No transition on a model claim, CI success or mailbox message.|

Explicit human grants are required for merging, release publication, production
deployment, infrastructure changes, new secrets, budget increases, destructive
operations, new outbound disclosures and physical device writes. A review
decision never implies another grant. An ambiguous result freezes the task
pending reconciliation with the authoritative system. Do not retry unknown
side effects. If evidence integrity is in doubt, preserve restricted originals,
invalidate dependent decisions and rerun from a trusted base after review.
