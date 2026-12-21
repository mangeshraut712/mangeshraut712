# A streaming tool that waited while holding the lock

[Case studies](../../README.md#case-studies) · [Google ADK Go PR #1980](https://github.com/google/adk-go/pull/1980) · Under review as of December 21, 2026

A model starts a lookup. It receives a message saying the lookup is pending. If the stream then fails, how does the model know to stop waiting?

As [issue #1976](https://github.com/google/adk-go/issues/1976) describes, the model could be left waiting after a tool failed. My patch sends the model a sanitized error with the original call ID and tool name. That introduced a second question. How could I guarantee the pending message arrived first?

## The deadlock a reviewer spotted

My first approach let the stream start, then waited at its first `yield`. The race tests passed. [A reviewer pointed out](https://github.com/google/adk-go/pull/1980#pullrequestreview-6440254207) that two tools in the same batch could still wait forever.

1. The streaming tool acquires a mutex and yields its first chunk while holding it.
2. The stream waits for confirmation that the pending response was written.
3. The batch can only send that response after a sibling tool finishes. That tool needs the same mutex.

The race detector checks for conflicting memory accesses. It can’t tell me whether the tool holding the mutex will ever release it.

## Moving the wait

I moved the wait [ahead of iterator entry](https://github.com/google/adk-go/blob/80441abf829c3d01e2a81e86e99fea9391c44235/internal/llminternal/tool_streams.go#L124-L152). The stream registers immediately so it can be canceled, but its handler starts only after the writer finishes sending the pending response. If the connection drops, the [old writer must exit](https://github.com/google/adk-go/blob/80441abf829c3d01e2a81e86e99fea9391c44235/internal/llminternal/live_flow.go#L448-L483) before the stream can send a follow-up on the new connection.

That ordering delays the handler’s side effects. It also gives a stop request a chance to prevent them entirely.

## Testing for progress

The [regression test](https://github.com/google/adk-go/blob/80441abf829c3d01e2a81e86e99fea9391c44235/internal/llminternal/streaming_tool_order_test.go#L745-L800) asks whether a sibling could acquire the mutex while the response is pending. It uses `TryLock` so a broken implementation fails an assertion instead of hanging the test.

Moving the wait back inside the iterator made the test fail. With the fix, it passed **30 shuffled runs on one CPU** under Go’s race detector, including the case where a stop arrives first.

The [workspace run](https://github.com/google/adk-go/pull/1980#issuecomment-7918680818) passed across 155 packages with tests. [Hosted CI](https://github.com/google/adk-go/actions/runs/50842786275) passed build, lint, dependency and race checks for both modules. The protocol tests used local WebSocket servers. Live-provider behavior and the full tool-approval exchange remain unverified.
