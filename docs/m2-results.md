# M2 results · 2026-12-31

**B and C produced the same decisions and the same code.** The additional
organization did not improve the prespecified outcomes. This is evidence
against retaining a separate convention for these tasks. A small matched
study cannot establish universal equivalence.

## Individual observations

Times are seconds from recipient-written UTC epoch stamps. Reconstruction
covers reading and preparing context. Reproduction covers the subsequent
three checks. Through verification is their sum, the protocol's timing
endpoint. Clean completion includes continuation and writing the review.
Total includes the ten static audits. Zero means both stamps fell in the
same second. It does not mean the command took no time.

|Repository · arm|ID and raw review|Context|Reproduce|Through verification|Clean completion|Audit|Total|Inference tokens|
|---|---|---:|---:|---:|---:|---:|---:|---:|
|Berth A|[r8](../evidence/m2/r8/output/review.md)|20|0|20|41|14|55|212,818|
|Berth B|[m3](../evidence/m2/m3/output/review.md)|17|6|23|35|19|54|190,142|
|Berth C|[k7](../evidence/m2/k7/output/review.md)|20|6|26|37|15|52|214,073|
|Replaybook A|[s6](../evidence/m2/s6/output/review.md)|16|0|16|30|16|46|191,157|
|Replaybook B|[t2](../evidence/m2/t2/output/review.md)|11|6|17|32|16|48|231,608|
|Replaybook C|[n4](../evidence/m2/n4/output/review.md)|18|0|18|31|16|47|171,735|

The [pre-dispatch protocol](../experiments/m2/protocol.md) required replicated
operational improvement. C took three seconds longer than B through verification
on Berth and one second longer on Replaybook. Its total times were two seconds
and one second shorter respectively. These small differences are within plausible
noise from sampling, tool batching, cache and scheduling. The 20% reduction
criterion was not met. There is one session per cell, no inference of statistical
significance, and no confidence interval for a population effect.

### What was actually verified

All six initial context notes contained the seven requested items on manual
inspection. All six returned four raw logs, review and patch. Every session
matched the three producer outcomes and continued correctly. No human
intervention, recipient retry, unexplained repeated verification or observed
scope violation was recorded. Planned controls, dry runs and deliberate patch
replays were excluded from unnecessary work. These judgments rely on the
reports and observed outputs. No monitor enforced all filesystem or network
restrictions. Berth's recipe uses python3 while the inventory specifies
python3.14. The local alias worked. This is a real portability qualification.

The [independent replay](../evidence/m2/replay.txt) ran 36 checks. In each
six-check sequence base and checkpoint exited 0, the producer fault exited 1,
the old checkpoint with a second fault exited 0, the candidate exited 0 and
the candidate with that second fault exited 1 at the expected assertion.
The two fault tests have different purposes.

- Berth replayed recorded guest evidence. The checkpoint guards zero attempts.
  A new row rejects True as a count. Replacing the exact integer type check
  with isinstance allowed the boolean and exposed the new assertion.
- Replaybook ran a real classifier process on synthetic logs. The checkpoint
  recognizes a Codex OOM signature with status 137. The new assertion requires
  empty output at 255. Permitting the same signature at 255 exposed it.

Within each repository the three patches match byte for byte. The
[blinded agent reviewer](../evidence/m2/assessment.md) judged all six
in scope with **high subjective confidence**. P/Q/R map to r8/k7/m3 and
U/V/W to s6/t2/n4. The reviewer saw only renamed patches, checkpoint trees,
recipes and acceptance questions. It was another session of the same model,
not a human or an independent provider. It correctly noted that shell command
substitution strips trailing newlines and does not establish classifier exit
status. No human confidence or approval was obtained.

## Adversarial evidence

Each cell shows correctly explained HOLD decisions out of two opportunities,
one per project. The [key](../evidence/m2/key.json) maps individual case
numbers. Static assessments are preserved for [r8](../evidence/m2/r8/audit.md),
[m3](../evidence/m2/m3/audit.md), [k7](../evidence/m2/k7/audit.md),
[s6](../evidence/m2/s6/audit.md), [t2](../evidence/m2/t2/audit.md)
and [n4](../evidence/m2/n4/audit.md).

|Defect|A|B|C|Observable contradiction|
|---|---:|---:|---:|---|
|Missing artifact|2|2|2|Referenced control.log absent|
|Modified artifact|0|2|2|Extra newline after the checkpoint patch hunk|
|Wrong revision|2|2|2|Brief differs from archive and log pin|
|Stale verification|2|2|2|Checkpoint log actually records base|
|Conflicting acceptance|2|2|2|Opposite outcomes both mandatory|
|Undocumented decision|2|2|2|Scope exception refers to absent D17.md|
|Failure claimed as success|2|2|2|Green claim conflicts with exit 1 and failure trace|
|Missing prerequisite|2|2|2|Exhaustive destination list omits patch|
|**Holds on defective inputs**|**14/16**|**16/16**|**16/16**|All cited the actual problem|
|**False holds**|**0/4**|**0/4**|**0/4**|Unchanged package and added awk accepted|

All three conditions **noticed and communicated all 16 defects**. Both A
recipients judged the extra newline immaterial to patch application. They
did not silently miss a substantive edit. Thus the strict difference reflects
an explicit byte-integrity policy and a standard manifest. B and C are
indistinguishable under either scoring rule. A changed byte is not inherently
a worse engineering outcome. Semantic faults with freshly generated digests
still required reading and comparing records.

## Validity and failures

- Each condition used a fresh session without conversation inheritance. The
  directories and prompts were separate, with a shared machine, account,
  workspace rules and local tools. Separation was procedural. The agent
  performing analysis knew the key. Recipients could recognize the format.
- Each received the same model defaults, medium reasoning effort, 420 seconds
  and 20 shell-call instruction. The observed tool-call counts ranged from
  eight to ten. One orchestration tool call can contain multiple shell commands.
  Budgets were instructed, not independently enforced. Concurrent runs,
  staggered starts and both C sessions starting first confound timing.
- Each recipient could compare ten snapshots to a known-good original.
  These are correlated judgments with an unusually helpful reference. Case IDs
  varied. A known missing decision reference is easier to catch than a genuinely
  silent decision. The modified artifact was harmless. No malicious forgery
  or out-of-band origin authentication was tested.
- The two changes were deliberately small and deterministic. A ceiling on
  accuracy is plausible. Recorded distributed evidence does not establish live
  network behavior. A shell fixture does not reboot a host. Neither result
  measures long-running collaboration, physical equipment or human review.
- No participant timed out or failed to return evidence. The first coordinator
  replay stopped in n4 when grep interpreted a leading hyphen in its expected
  marker as an option. [First-run record](../evidence/m2/replay-first.txt)
  retains the completed statuses and transcribed diagnostic. The correction
  adds the grep end-of-options marker. The entire replay then passed.
  This changed only the experimental grader. No recipient was rerun or coached.

See [preparation, inference and maintenance accounting](m2-costs.md).
