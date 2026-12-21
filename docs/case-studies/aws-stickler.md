# Why did two decimals match only inside a set?

[Case studies](../../README.md#case-studies) · [AWS Stickler PR #716](https://github.com/awslabs/stickler/pull/716) · Under review as of December 21, 2026

In Python, `Decimal("1")` and `Decimal("1.0")` have the same numeric value. Stickler’s exact comparator also cares how they’re written. I found that putting each value in a set changed a mismatch into a perfect score.

```python
from decimal import Decimal
from stickler.comparators import ExactComparator

compare = ExactComparator().compare
a, b = Decimal("1"), Decimal("1.0")
print(compare(a, b))      # 0.0 before and after
print(compare({a}, {b}))  # 1.0 before, 0.0 after
```

## What makes two members equal?

The scalar comparison used text. The set comparison still allowed Python’s numeric equality to collapse those two decimals. Converting every member to text would solve this example but create another problem. Both `1` and `Fraction(1)` print as `1`, and the set comparison needs to distinguish their types.

I changed [how Stickler builds comparison keys](https://github.com/awslabs/stickler/blob/bb6a8e8dcf698ba955eda4f73c2bca96dc73cb5d/src/stickler/comparators/exact.py#L139-L177). Non-string members keep their type alongside their text. String subclasses use their displayed text. Inside a tuple, Python displays each item using `repr`, so the comparison preserves that distinction through nested containers.

That last rule matters for a string enum whose member prints as `A`. It can match the plain string `"A"` directly, yet look different when each appears inside a tuple. The [regression tests](https://github.com/awslabs/stickler/blob/bb6a8e8dcf698ba955eda4f73c2bca96dc73cb5d/tests/common/comparators/test_exact.py#L270-L373) cover both cases through three nesting depths.

## Keeping the comparison fair

PR #716 builds on [#715](https://github.com/awslabs/stickler/pull/715), which handles NaN values. I kept all 81 tests fixed and swapped only the comparator implementation.

| Implementation | Passed | Failed |
| --- | ---: | ---: |
| Comparator from #715 | 63 | 18 |
| Proposed change in #716 | 81 | 0 |

All 81 passed on Python 3.10 and 3.12. I also ran the exact and semantic suites on Linux, where wider `longdouble` values exercised two precision cases that macOS skipped. **All 118 passed.**

The [full macOS run on the PR commit](https://github.com/awslabs/stickler/pull/716#issuecomment-7918888327) recorded 8,151 passes, four skips and two expected failures in other features. Hosted CI still needed maintainer authorization at the time of that run.
