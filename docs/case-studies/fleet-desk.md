# When is an approved pull request ready?

A reviewer approves a change. The branch is clean and GitHub can merge it. The test runner is still waiting for a machine. Where should the pull request appear?

Fleet Desk keeps that row out of both **CLEAN / APPROVED** and **CI-red** until the runner reports a result. If another check fails while the first one waits, the failure remains visible.

## Why an empty list can mislead

The board reads a saved snapshot. Both a passing run and a queued run can produce an empty list of failed checks. Counting failures alone loses the difference before the UI sees the row.

The [snapshot exporter](https://github.com/mangeshraut712/fleet-desk/blob/c6134143db21441a7f7199bcd64edfe865b0d479/scripts/fetch-live-prs.mjs#L145-L166) keeps pending work and failure names in separate fields. The [board filters](https://github.com/mangeshraut712/fleet-desk/blob/c6134143db21441a7f7199bcd64edfe865b0d479/src/pr-helpers.ts#L26-L32) use both. For a clean, mergeable, approved change, the difference looks like this.

| Observed checks | CLEAN / APPROVED | CI-red |
| --- | --- | --- |
| All passed | Yes | No |
| Lint still running | No | No |
| Lint running and unit tests failed | No | Yes |
| Unit tests failed | No | Yes |

Older snapshots can omit the pending flag. The board accepts them for compatibility, so a saved ready list is only as current as the data it contains. Check the live PR before merging.

## Reproduce the decision

With Node 24 and Git, run the [offline regression](https://github.com/mangeshraut712/fleet-desk/blob/c6134143db21441a7f7199bcd64edfe865b0d479/scripts/fetch-live-prs.test.mjs#L220-L247) at the revision described here.

```sh
git clone https://github.com/mangeshraut712/fleet-desk.git
cd fleet-desk
git switch --detach c6134143db21441a7f7199bcd64edfe865b0d479
node --test --test-name-pattern="unfinished checks" scripts/fetch-live-prs.test.mjs
```

The test passes synthetic check results through the exporter, serializes the snapshot and reads it back through the board parser. That round trip catches a lost pending flag even if the exporter computed it correctly. The mixed case also checks that a failed unit test survives alongside running lint.

[Try the public sample board](https://mangeshraut712.github.io/fleet-desk/). Its records are examples. The test above supplies the pending case.
