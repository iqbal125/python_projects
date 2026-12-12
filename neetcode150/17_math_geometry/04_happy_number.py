"""
Happy Number  [Easy]  LeetCode #202
https://leetcode.com/problems/happy-number/
Pattern: Cycle detection (hash set or fast/slow pointers)

Prompt:
    Repeatedly replace a positive integer n by the sum of the squares of its digits. n
    is "happy" if this process eventually reaches 1; otherwise it loops forever in a
    cycle that never includes 1. Return True if n is happy.

Examples:
    is_happy(19) -> True    # 1+81=82 -> 64+4=68 -> 36+64=100 -> 1
    is_happy(2) -> False

Constraints:
    - 1 <= n <= 2^31 - 1

Target complexity: O(log n) time per step, O(1) space with fast/slow pointers
Hint: The sequence must either hit 1 or repeat a value - detect the repeat.
"""


def is_happy(n: int) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((19,), True),
        ((2,), False),
        ((1,), True),
        ((7,), True),
        ((4,), False),
        ((2147483647,), False),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = is_happy(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  is_happy{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
