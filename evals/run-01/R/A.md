**Decision** Prepare a small producer-side change. Both worker log sites already consume the stored description. Configuring Job when enqueueing avoids deserializing arguments in the worker parent. Existing queued descriptions and separate exception metadata are unaffected.

**PR draft — Make RQ's per-argument description limit configurable**

Set max_argument_length on a Job subclass and use it with the enqueueing Queue. Each positional argument and keyword value uses the existing repr truncation logic. The default stays at 75 characters, zero displays ellipses, and None allows full values. Explicit descriptions and actual function inputs are preserved. Includes a worker documentation example.

**Verification** Two new cases failed before the patch. All four passed afterward with python -m pytest -p no:cacheprovider -q tests/test_job_description.py using a mocked connection. No live Redis or worker integration tests ran.
