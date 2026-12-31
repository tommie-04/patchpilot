Local patch. The worker logs the persisted description on dequeue and success. A Job subclass lets producers set a per-argument limit for new jobs using the existing Queue hook. Existing jobs retain their descriptions. This is a display limit, not sensitive data redaction. Upstream activity could not be checked offline.

## PR draft — Allow custom jobs to set the per-argument description limit

Job.get_call_string hardcoded 75 characters for each argument. Set `description_arg_max_length` on a Job subclass used by the enqueueing queue to shorten each positional and keyword value while keeping description logging enabled. The default stays at 75. The worker docs show the configuration.

The new `TestJob.test_description_argument_length` failed on the base and passed after the change. With a limit of 3, the stored description is `f(123..., 123, key=567...)` and the original values are intact. I invoked the test method and the existing Unicode case directly with a mock Redis connection. Separate local checks passed for the default, None, zero and explicit descriptions. No live Redis, end-to-end worker or full-suite run.
