**Discuss before patching.** Should the worker cap apply only to jobs explicitly marked as having generated descriptions, preserving unmarked jobs until producers upgrade? Existing records lack provenance. Rebuilding every call could expose arguments behind a custom label like “safe label”. Comparing text is unreliable because repr can change and the enqueue CLI generates uncapped descriptions.

**Local evidence.** With a mock connection, I round-tripped Job.create through to_dict and restore using 90-character positional and keyword values. Both kept their stored 75-character repr prefixes plus ellipses. Custom and CLI-style descriptions also survived unchanged. BaseWorker logs this stored text at dequeue and success. Changing Job.get_call_string alone affects future jobs and other consumers.

**Proposed scope.** Add an optional worker and CLI setting, propagated through SpawnWorker. Keep default output, disabled logging and stored text intact. For eligible jobs, reuse rq.utils.get_call_string at both log sites. Guard against deserialization failures and argument mutation. Test both messages, custom labels and already queued jobs.

Repeat with get_call_string('f', (1234, 12345), {'b': 45678}, 4). I saw f(1234, 1234..., b=4567...). Zero yielded ellipses and −1 exposed all but the last character. Propose positive integers only. No live Redis or upstream review.
