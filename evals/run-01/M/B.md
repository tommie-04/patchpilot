Local patch for develop. The offline snapshot did not include current issue or PR discussion. Ignoring indentation, the only production change moves the start of the try block. The semaphore logic and executor rejection fallback stay intact.

## PR draft — [ISSUE #11804] Avoid a second failure callback on async send timeout

### Which Issue(s) This PR Fixes

- Fixes #11804

### Brief Description

With async backpressure enabled, a timeout callback that throws RejectedExecutionException triggered the executor fallback. Running the send task inline then delivered a second timeout. Catch rejection only around executor.submit so the original callback exception propagates directly.

### How Did You Test This Change?

The new DefaultMQProducerTest.testAsyncTimeoutCallbackRejection calls send with zero timeout and checks for exactly one RemotingTooMuchRequestException callback and propagation of the same exception instance thrown by the callback. On the base, Mockito recorded two calls.

After the patch, all 44 tests in DefaultMQProducerTest passed locally with JDK 17, including the new regression. The fixture logged unavailable localhost NameServer connections. Static analysis, coverage and the full suite were not run.

```sh
mvn -o -Dspotbugs.skip=true -Dcheckstyle.skip=true -Djacoco.skip=true -pl client -am -Dtest=DefaultMQProducerTest -Dsurefire.failIfNoSpecifiedTests=false -DfailIfNoTests=false test
```
