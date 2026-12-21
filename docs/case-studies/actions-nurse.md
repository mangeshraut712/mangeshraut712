# Actions Nurse found the failing test, then crashed

[Case studies](../../README.md#case-studies) · [Merged PR #53](https://github.com/mangeshraut712/actions-nurse/pull/53) · [Follow-up commit](https://github.com/mangeshraut712/actions-nurse/commit/415dae46b2f77ca430bc68c2962109d46b0d2a32)

I built Actions Nurse to answer a question I kept asking while scrolling through failed CI jobs. **Which line should I look at first?** In this two-line excerpt, the exit code tells me the job failed. The assertion tells me where to start.

```text
Process completed with exit code 1.
E   AssertionError: fixture did not match
```

I ran the excerpt through the offline CLI with the assertion colored red, as it might appear in a terminal. Changing only the characters between lines could turn a correct diagnosis into a crash.

## One log, two interpretations

In PR #53 I redacted sensitive values before log excerpts reached job summaries, handled blank input and fixed pytest rerun suggestions for Windows-style line endings. After that merge, the rule matcher understood carriage returns on their own. The code that located the matching line still searched a different version of the log.

The matcher stripped terminal colors and normalized line endings. The line lookup stripped only the colors. With a lone carriage return, the second search found no match. The CLI tried to read the position of that missing match and exited before showing the evidence.

In the follow-up I made [rule matching](https://github.com/mangeshraut712/actions-nurse/blob/415dae46b2f77ca430bc68c2962109d46b0d2a32/action/nurse_cli.py#L220-L231) and [line lookup](https://github.com/mangeshraut712/actions-nurse/blob/415dae46b2f77ca430bc68c2962109d46b0d2a32/action/nurse_cli.py#L575-L581) use the same normalization function.

## What the CLI printed

| Line ending | After PR #53 | After the follow-up |
| --- | --- | --- |
| LF (`\n`) | pytest, line 2 | pytest, line 2 |
| CRLF (`\r\n`) | pytest, line 2 | pytest, line 2 |
| CR (`\r`) | Crashed, exit 1 | pytest, line 2 |

The [packaged CLI test](https://github.com/mangeshraut712/actions-nurse/blob/415dae46b2f77ca430bc68c2962109d46b0d2a32/tests/skill-installer.test.mjs#L11-L34) installs the package in a temporary directory and checks all three variants. A test of the classifier alone would have passed before the fix.

To try the case that failed, run this from the follow-up checkout with Node.js 22 and Python 3.12.

```sh
printf 'Process completed with exit code 1.\r\033[31mE   AssertionError: fixture did not match\033[0m\r' |
  node cli/actions-nurse.mjs triage
```

The first line should read `Evidence: line 2 · Unit tests / pytest (inferred)`.
