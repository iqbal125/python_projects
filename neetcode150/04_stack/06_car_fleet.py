"""
Car Fleet  [Medium]  LeetCode #853
https://leetcode.com/problems/car-fleet/
Pattern: Sort by position + monotonic stack of arrival times

Prompt:
    `n` cars drive along a one-lane road toward the same destination at mile `target`.
    Car i starts at position[i] (all distinct) and drives at speed[i] miles per hour.

    Cars can't pass each other: when a car catches up to a slower car ahead, it slows to
    match and the two continue together as one fleet. A car that catches another exactly
    at the destination also joins that fleet. Return how many fleets reach the
    destination.

Examples:
    car_fleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]) -> 3
    car_fleet(100, [0, 2, 4], [4, 2, 1]) -> 1

Constraints:
    - 1 <= n <= 10^5
    - 0 < target <= 10^6
    - 0 <= position[i] < target, all distinct
    - 0 < speed[i] <= 10^6

Target complexity: O(n log n) time, O(n) space
Hint: Process cars from closest-to-target backwards and compare each one's arrival time.
"""


def car_fleet(target: int, position: list[int], speed: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]), 3),
        ((10, [3], [3]), 1),
        ((100, [0, 2, 4], [4, 2, 1]), 1),
        ((10, [6, 8], [3, 2]), 2),
        ((10, [0, 4, 2], [2, 1, 3]), 1),
        ((10, [8, 3, 7, 4, 6, 5], [4, 4, 4, 4, 4, 4]), 6),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = car_fleet(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  car_fleet{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
