"""
Koko Eating Bananas  [Medium]  LeetCode #875
https://leetcode.com/problems/koko-eating-bananas/
Pattern: Binary search on the answer

Prompt:
    There are `len(piles)` piles of bananas, pile i holding piles[i], and the guards
    return in `h` hours. Koko picks an eating speed `k` (bananas per hour). Each hour
    she chooses one pile and eats `k` bananas from it; if that pile has fewer than `k`
    left she finishes it and eats nothing more that hour. Return the smallest integer
    `k` that lets her finish every pile within `h` hours.

Examples:
    min_eating_speed([3, 6, 7, 11], 8) -> 4
    min_eating_speed([30, 11, 23, 4, 20], 5) -> 30
    min_eating_speed([30, 11, 23, 4, 20], 6) -> 23

Constraints:
    - 1 <= len(piles) <= 10^4
    - len(piles) <= h <= 10^9
    - 1 <= piles[i] <= 10^9

Target complexity: O(n log(max(piles))) time, O(1) space
Hint: If speed k is fast enough, so is every speed above it - binary search for the boundary.
"""


def min_eating_speed(piles: list[int], h: int) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([3, 6, 7, 11], 8), 4),
        (([30, 11, 23, 4, 20], 5), 30),
        (([30, 11, 23, 4, 20], 6), 23),
        (([1], 1), 1),
        (([1000000000], 2), 500000000),
        (([312884470], 312884469), 2),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = min_eating_speed(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  min_eating_speed{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
