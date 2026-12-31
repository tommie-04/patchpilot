"""Check either RQ replay using a mock connection. Run with PYTHONPATH=."""
from unittest.mock import Mock

from rq import Queue
from rq.job import Job

key = next(k for k in ('max_argument_length', 'description_arg_max_length') if hasattr(Job, k))


def make(limit, description=None):
    short_job = type('Short', (Job,), {key: limit})
    queue = Queue(connection=Mock(), job_class=short_job)
    job = queue.create_job('f', args=(12345, 12), kwargs={'k': 67890}, description=description)
    assert job.args == (12345, 12) and job.kwargs == {'k': 67890}
    return job.description


assert make(3) == 'f(123..., 12, k=678...)'
assert make(3, 'user') == 'user'
assert make(None) == 'f(12345, 12, k=67890)'
assert make(0) == 'f(..., ..., k=...)'
assert getattr(Job, key) == 75
print(key, 'normal, explicit, unlimited, zero, default and original arguments OK')
try:
    print('negative limit:', make(-1))
except ValueError:
    print('negative limit: ValueError')
