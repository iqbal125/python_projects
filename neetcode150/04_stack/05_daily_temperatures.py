"""
Daily Temperatures  [Medium]  LeetCode #739
https://leetcode.com/problems/daily-temperatures/
Pattern: Monotonic stack

Prompt:
    `temperatures[i]` is the temperature on day i. Return a list `answer` where
    answer[i] is the number of days after day i until a strictly warmer day arrives, or
    0 if none ever does.

Examples:
    daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) -> [1, 1, 4, 2, 1, 1, 0, 0]
    daily_temperatures([30, 60, 90]) -> [1, 1, 0]

Constraints:
    - 1 <= len(temperatures) <= 10^5
    - 30 <= temperatures[i] <= 100

Target complexity: O(n) time, O(n) space
Hint: Keep a stack of days that are still waiting for a warmer day.
"""


def daily_temperatures(temperatures: list[int]) -> list[int]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([73, 74, 75, 71, 69, 72, 76, 73],), [1, 1, 4, 2, 1, 1, 0, 0]),
        (([30, 40, 50, 60],), [1, 1, 1, 0]),
        (([30, 60, 90],), [1, 1, 0]),
        (([50],), [0]),
        (([90, 80, 70],), [0, 0, 0]),
        (([70, 70, 71],), [2, 1, 0]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = daily_temperatures(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  daily_temperatures{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
