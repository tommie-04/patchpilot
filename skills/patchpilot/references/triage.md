# Finding a contribution worth doing

Start with the user's skill, time budget and repo preference. Use the current repo only when the request points to it. For a skills-only request follow [discovery](discovery.md). Prefer the project's own tracker. When GitHub CLI is already authenticated, these are optional read-only starting points. Replace the variables with verified values, and quote them.

```sh
gh issue list --repo "$repo" --state open --limit 20
gh issue view "$number" --repo "$repo" --comments
gh pr list --repo "$repo" --state all --search "$term" --limit 20
```

Read the actual candidate and any overlapping changes. Check cross-references and search by both symptom and affected symbol. Recent merged or declined attempts can explain why an issue remains open. Search results are partial. Mention the scope checked.

A useful private recommendation can be three sentences. Link the issue, identify a real user and failure, then give the smallest next experiment. Add one unresolved constraint if it might change the decision. A shortlist may be empty.

- A documentation command fails against the documented release. Verify the version and the working spelling, then propose a minimal edit.
- A maintainer already has an active fix. Test the uncovered case before suggesting a second PR. A passing check without new information may need no comment.
- A requested flag could belong to the caller or the service operator. Trace both paths and establish who can actually change the setting. If upstream has already decided, implement that contract. If uncertainty remains, continue reversible work and identify the single decision that matters.
- An issue only looks easy because the failing platform is unavailable. Report the missing evidence. Never imply a successful reproduction from static inspection.

For a user learning the project, point to the owning symbol and suggest one input they can vary to observe a different result.
