# Review replies in context

These are invented examples. Use only facts from the current thread and current revision. Match the project's language. Keep diagnosis and learning notes private unless they clarify a decision.

### “Can you cut the tests?”

Read the assertion that would fail if the bug returned. Compare the tests that check public behavior against those that just repeat how the code is wired. If only a draft was requested before changes:

> I’ll keep the regression that fails on the old version and drop the assertions about which helper gets called.

After doing that work and actually running those checks:

> Removed the helper-call assertions. The remaining test fails on the base and passes on this branch.

If two tests look alike but one covers a different failure, show the smallest input that distinguishes them. Avoid defending test count in the abstract.

### “Already fixed in the other PR.”

Check the other head, using an isolated copy where possible. When both patches handle the case, stop work on a competing change. If the other patch still misses a specific case, offer that evidence in the existing discussion when authorized.

> I tried the current patch with a title containing three spaces. It still creates a blank entry. An empty string is handled correctly.

### “Did CI pass?”

If only a targeted rerun succeeded, say so.

> The parser tests passed locally. The full run failed in the filesystem tests, and I haven't isolated the cause yet.

### “Can you rebase and sign?”

Check branch ownership and local edits first. A reviewer request doesn't grant permission to rewrite a shared branch or attest on the user's behalf. Identify the exact outstanding step privately. Avoid a public promise until the contributor can meet it.

### When no reply is useful

A bot summary, an already resolved thread, or a duplicate notification rarely needs a response. When the user asked for a reply, explain privately why silence may be preferable or provide a short acknowledgement if requested.
