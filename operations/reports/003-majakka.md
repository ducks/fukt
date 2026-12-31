# Majakka · What should “Unverified” mean to a reader?

**Discussion brief · 31 December 2026 · public sources only**

Majakka is a local address book for Freenet. A reader gives a directory entry a private name and can later review changes. Lookups work offline. My design question is how much trust information belongs in a static page when the directory may have changed since the page was generated.

**What exists.** The documented workflow pipes search results into a Python renderer. The generated pages have a shared “Cached listings · Unverified” notice. The index shows titles and origins. Each detail page also displays an evidence status and lets the reader copy the address. The trust model distinguishes the reader’s current trust choice, the last accepted checkpoint and the checkpoint at pin time. These facts come from source inspection. We have no evidence here about how readers interpret the labels.

**Risk to discuss.** A reader might take a source check as a promise that content is current, or dismiss useful provenance because of the blanket warning. A saved page cannot establish what has happened since export.

**Decision for Jake.** Should the index retain a single caution, or explain source evidence separately from freshness? Would a short detail-page explanation suffice? Keep the discussion within the existing offline, script-free experience. Exclude automatic refresh, publishing private data and redirecting readers to a live site.

**Recommendation for discussion.** Compare the current label with “Saved copy · may have changed” plus a separate explanation of what was checked, where known. Test the wording against an imported listing and a previously trusted source. What should a reader be able to conclude in each case? This is a proposal. No copy or implementation has been approved.

Evidence at public revision 656500bb — [workflow](https://github.com/ducks/majakka/blob/656500bb466fb5c6604c68aca0f1d76b66528d24/README.md#L118-L128), [renderer](https://github.com/ducks/majakka/blob/656500bb466fb5c6604c68aca0f1d76b66528d24/scripts/directory.py#L1-L45), [trust distinctions](https://github.com/ducks/majakka/blob/656500bb466fb5c6604c68aca0f1d76b66528d24/docs/trust.md#L112-L120).
