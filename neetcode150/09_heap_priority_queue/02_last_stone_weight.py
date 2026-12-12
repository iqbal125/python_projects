"""
Last Stone Weight  [Easy]  LeetCode #1046
https://leetcode.com/problems/last-stone-weight/
Pattern: Max-heap simulation

Prompt:
    You have stones with positive integer weights. Repeatedly take the two
    heaviest stones x <= y and smash them together:
      - if x == y both are destroyed,
      - otherwise x is destroyed and y's weight becomes y - x.
    Continue until at most one stone is left. Return its weight, or 0 if none remain.

Examples:
    last_stone_weight([2, 7, 4, 1, 8, 1]) -> 1
    last_stone_weight([1]) -> 1
    last_stone_weight([2, 2]) -> 0

Constraints:
    - 1 <= len(stones) <= 30
    - 1 <= stones[i] <= 1000

Target complexity: O(n log n) time, O(n) space
Hint: Python's heapq is a min-heap; push negated weights to simulate a max-heap.
"""

import copy


def last_stone_weight(stones: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([2, 7, 4, 1, 8, 1],), 1),
        (([1],), 1),
        (([2, 2],), 0),
        (([10, 4, 2, 10],), 2),
        (([3, 7, 2],), 2),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = last_stone_weight(*copy.deepcopy(args))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  last_stone_weight{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
