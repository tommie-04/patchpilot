# Handle maintainer feedback

Read the whole thread, current diff, issue and actual project rules. Identify whether the concern is scope, behavior, evidence or wording. Compare comparable merged work before changing code. Load [patch](patch.md) for requested edits. If interpretations change the contract, ask one narrow question instead of guessing. Don't reply merely because a bot or duplicate notification arrived.

Lead with the change or direct answer, then the relevant test result or remaining question. Use the thread's language. Only claim completed work after verification. Examples below are invented; substitute actual facts.

**"Can you cut the tests?"** Keep a regression that fails on the old code; remove call-through assertions that add no separate coverage.

> Removed the helper-call assertions. The remaining regression fails on the base and passes on this branch.

**"Already fixed elsewhere."** Verify the other head. Stop if it covers the case. If not, offer the smallest missing input to the existing discussion.

> Three spaces still create a blank entry; an empty string is handled correctly.

**"Did CI pass?"** Don't present an isolated rerun as a full pass.

> The parser tests passed locally. The full run failed in the filesystem tests, and I haven't isolated the cause yet.

**"Rebase and sign."** Verify branch ownership and local edits. Don't rewrite shared history or attest for the contributor. Ask for any action that only the contributor can perform.

For disagreement, show a smallest counterexample and a narrower alternative. Silence or a short acknowledgement may be better than another status post.
