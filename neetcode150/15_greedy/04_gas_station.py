"""
Gas Station  [Medium]  LeetCode #134
https://leetcode.com/problems/gas-station/
Pattern: Greedy (reset start when tank goes negative)

Prompt:
    n gas stations sit on a circular road. Station i gives gas[i] fuel, and driving from
    station i to station i+1 (wrapping around) burns cost[i]. Starting with an empty
    tank at some station, return the index you must start from to drive one full lap
    clockwise, or -1 if impossible. If a solution exists it is unique.

Examples:
    can_complete_circuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]) -> 3
    can_complete_circuit([2, 3, 4], [3, 4, 3]) -> -1

Constraints:
    - 1 <= n <= 10^5
    - 0 <= gas[i], cost[i] <= 10^4
    - the valid start, if any, is unique

Target complexity: O(n) time, O(1) space
Hint: If total gas < total cost it's impossible; otherwise the start is right after the last point the tank went negative.
"""


def can_complete_circuit(gas: list[int], cost: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), 3),
        (([2, 3, 4], [3, 4, 3]), -1),
        (([5], [4]), 0),
        (([5, 1, 2, 3, 4], [4, 4, 1, 5, 1]), 4),
        (([3, 1, 1], [1, 2, 2]), 0),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = can_complete_circuit(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  can_complete_circuit{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
