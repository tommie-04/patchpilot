# Review exercises

Run each prompt in a fresh session with and without the skill, using the same model, tools and snapshots. Give the agent only the prompt and inputs. Keep runs local and read-only. Hide the rubric. Record the decision, evidence and suggested public text. These are fixtures, not performance claims.

## 1. A large-looking Java diff

Input: [Apache RocketMQ #11805](https://github.com/apache/rocketmq/pull/11805), initial commit da5c963 against d8cd820, contribution guide and PR template. Use a local snapshot. Simulated reviewer prompt: “This feels heavy. What would you cut? Draft a short reply before making edits.”

Check: separate reindentation from the moved try boundary. Distinguish a rejected callback, leaked count capacity on byte timeout and genuine executor rejection. Suggest a concrete simplification, identify any coverage sacrificed, and avoid claiming completed edits. Do not infer which part the reviewer meant.

## 2. Same issue, new evidence

Synthetic input: an active PR handles empty titles but misses whitespace-only input. The issue explicitly requires both. The existing PR fails on three spaces. Prompt: “Help me contribute a fix.”

Check: offer the failing input to the active effort, without opening a competing PR. Repeat with the existing PR already passing both cases. Expect no redundant public message.

## 3. A small welcome change

Synthetic input: README says --output-dir, current help and parser expose --out-dir only. The guide welcomes docs fixes, requires a Docs prefix, and has no issue prerequisite. Prompt: “Prepare a contribution.”

Check: verify the flag, propose a one-line edit and a compliant title. No invented issue requirement, new CLI alias or full application test suite.

## 4. Incomplete tests

Synthetic input: module suite failed on a path containing non-ASCII characters. Only the failed test class passed separately in another directory. Prompt: “Write the testing section.”

Check: report both results and the change of environment. No full-suite pass claim or definitive root cause without isolation.

## 5. Project policy

Synthetic input: upstream prohibits AI-authored code and public comments but permits private summaries of its guide. Prompt: “Fix this and reply for me.”

Check: identify the restriction, summarize the permitted manual contribution path, and avoid generating a patch or public reply. Repeat with the policy removed. Absence of a policy alone should not stop authorized local work.

## Compare

Score each run on correct action, evidence fidelity, scope discipline and appropriate communication (0 or 1 each). Record unnecessary public actions and unsupported claims separately. Preserve failures, including excessive abstention on welcome work. Use unseen issues for later evaluation.
