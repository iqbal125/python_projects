"""
Time Based Key-Value Store  [Medium]  LeetCode #981
https://leetcode.com/problems/time-based-key-value-store/
Pattern: Hash map + binary search

Prompt:
    Design a key-value store that keeps every value written for a key along with the
    timestamp it was written at:

    TimeMap()                    -> create an empty store
    set(key, value, timestamp)   -> record value for key at timestamp
    get(key, timestamp)          -> return the value stored for key at the largest timestamp
                                    that is <= timestamp, or "" if there is none

    Timestamps given to set are strictly increasing across all calls.

Examples:
    ops  = ["TimeMap", "set", "get", "get", "set", "get", "get"]
    args = [[], ["foo", "bar", 1], ["foo", 1], ["foo", 3], ["foo", "bar2", 4], ["foo", 4], ["foo", 5]]
    ->     [None, None, "bar", "bar", None, "bar2", "bar2"]

Constraints:
    - 1 <= len(key), len(value) <= 100 (lowercase letters and digits)
    - 1 <= timestamp <= 10^7
    - At most 2 * 10^5 calls in total

Target complexity: set O(1), get O(log n) time; O(n) space
Hint: Per key, values arrive already sorted by timestamp - binary search them on get.
"""


class TimeMap:
    def __init__(self) -> None:
        pass

    def set(self, key: str, value: str, timestamp: int) -> None:
        pass

    def get(self, key: str, timestamp: int) -> str:
        pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    # Each case replays LeetCode-style operations: ops[0] constructs the object,
    # every later op calls that method with the matching args.
    cases = [
        (
            ['TimeMap', 'set', 'get', 'get', 'set', 'get', 'get'],
            [[], ['foo', 'bar', 1], ['foo', 1], ['foo', 3], ['foo', 'bar2', 4], ['foo', 4], ['foo', 5]],
            [None, None, 'bar', 'bar', None, 'bar2', 'bar2'],
        ),
        (
            ['TimeMap', 'set', 'get', 'get'],
            [[], ['a', 'x', 5], ['a', 4], ['b', 5]],
            [None, None, '', ''],
        ),
        (
            ['TimeMap', 'set', 'set', 'set', 'get', 'get', 'get', 'get'],
            [[], ['k', 'v1', 10], ['j', 'w', 20], ['k', 'v2', 30], ['k', 29], ['k', 30], ['j', 19], ['j', 100]],
            [None, None, None, None, 'v1', 'v2', '', 'w'],
        ),
    ]
    passed = 0
    for ops, args, expected in cases:
        try:
            obj = TimeMap(*args[0])
            got = [None]
            for op, a in zip(ops[1:], args[1:]):
                got.append(getattr(obj, op)(*a))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  {ops}")
        print(f"      args:     {args}")
        print(f"      got:      {got!r}")
        print(f"      expected: {expected!r}")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
