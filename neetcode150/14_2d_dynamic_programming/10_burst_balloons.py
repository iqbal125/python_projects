"""
Burst Balloons  [Hard]  LeetCode #312
https://leetcode.com/problems/burst-balloons/
Pattern: Interval DP (choose the LAST balloon burst in a range)

Prompt:
    Balloons in a row are labelled with nums. Bursting balloon i earns
    left * nums[i] * right, where left and right are the values of its current
    neighbours (a missing neighbour off either end counts as 1). After a burst the
    neighbours become adjacent. Burst all balloons and return the maximum total coins.

Examples:
    max_coins([3, 1, 5, 8]) -> 167   # 3*1*5 + 3*5*8 + 1*3*8 + 1*8*1
    max_coins([1, 5]) -> 10

Constraints:
    - 1 <= len(nums) <= 300
    - 0 <= nums[i] <= 100

Target complexity: O(n^3) time, O(n^2) space
Hint: Pad with 1s; for each range, try every balloon as the last one to pop inside it.
"""


def max_coins(nums: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([3, 1, 5, 8],), 167),
        (([1, 5],), 10),
        (([5],), 5),
        (([1, 2, 3],), 12),
        (([0],), 0),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = max_coins(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  max_coins{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
