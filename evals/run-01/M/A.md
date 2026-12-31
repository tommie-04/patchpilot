**Decision** Prepare a client fix for develop. The callback executes synchronously on a permit timeout. Its RejectedExecutionException used to enter the executor fallback and run the send a second time. Restricting the catch to submit leaves genuine executor rejection handling unchanged.

## PR draft — [ISSUE #11804] Propagate async backpressure callback failures once

### Which Issue(s) This PR Fixes

- Fixes #11804

### Brief Description

Move both permit checks outside the executor rejection handler. A timeout now invokes onException once and propagates any rejection thrown by the callback.

### How Did You Test This Change?

Added AsyncBackpressureTest with an unstarted producer, backpressure enabled and a zero timeout. It verifies one semaphore count timeout and identity of the propagated callback exception without requiring a broker.

Verified in isolated copies with JDK 17 and offline Maven. Before the fix the test failed with expected 1 callback but observed 2. Afterward 1 test passed, with zero Checkstyle violations. The passing command was `mvn -o -Dspotbugs.skip=true -Djacoco.skip=true -pl client -am -Dtest=AsyncBackpressureTest -Dsurefire.failIfNoSpecifiedTests=false test`.
