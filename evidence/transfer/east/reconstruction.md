# Cost coverage handoff

The handoff identifies ducks/model-fingerprint at 023233d56393fb877a0cc5fc4eb4e5fc91db466f as the base. The archive is a source subset without Git history, so its provenance cannot be independently checked here. Input SHA-256 values follow.

08af5dcd08dba6f259e0b2588dc6c704690554af6d745cc875cf7999adcfbea6  input/HANDOFF.md
e52ee5bb6dfe0de8813d6af0b06cc2e4b2f6f90c2b533c0f0dee5e277bdb9a78  input/checkpoint.patch
2b8c48d77506f6c8050b58bb7a161f27f832d9b9f280a038801f770ed19d8674  input/source.tar.gz
366728938c7192fd80861c189fa8c52a7e4add0347659437650de66baa8be0f0  input/evidence/base.log
19dce7256c14dd8f2822bd18c9e3472c67e8e4fb733a484cf58fda7f9f25da63  input/evidence/checkpoint.log

The supplied checkpoint adds a zero versus missing regression to tests/test_core.py. The logs show 35 passing base tests and 36 at checkpoint. Dropping zero costs from filtered usage in model_fingerprint/core.py run_probe reportedly fails coverage with 0 != 4. No original control diff or raw failure log is supplied, so recreate this mutation in isolation. The amount total alone cannot show whether pricing was supplied. A mixed report must sum to 0.125 and count both priced successes, including the free one.

Next extract offline copies, reproduce base and checkpoint (patch -p1), then confirm that isolated failure. Run the two inspected native test recipes in order, stopping on failure. Add only one method to tests/test_core.py on the checkpoint. Use FakeClient with collect, one target and one worker, four successes priced 0.125, 0, absent, absent and three unchanged HTTP 400s. Expect 37 passing tests and successful compilation. Keep inputs unchanged, use no network, real credentials, installations or dependency changes, and stop at local review without commit, approval, release or publication.
