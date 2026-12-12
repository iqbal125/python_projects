"""
Hand of Straights  [Medium]  LeetCode #846
https://leetcode.com/problems/hand-of-straights/
Pattern: Greedy with counts (always start from the smallest card)

Prompt:
    Given a hand of cards (integers) and a group size, return True if the cards can be
    split into groups of exactly group_size cards where each group consists of
    consecutive values (e.g. 4, 5, 6). Every card must be used.

Examples:
    is_n_straight_hand([1, 2, 3, 6, 2, 3, 4, 7, 8], 3) -> True   # [1,2,3] [2,3,4] [6,7,8]
    is_n_straight_hand([1, 2, 3, 4, 5], 4) -> False

Constraints:
    - 1 <= len(hand) <= 10^4
    - 0 <= hand[i] <= 10^9
    - 1 <= group_size <= len(hand)

Target complexity: O(n log n) time, O(n) space
Hint: The smallest remaining card must start a group - try to build that group from it.
"""


def is_n_straight_hand(hand: list[int], group_size: int) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 2, 3, 6, 2, 3, 4, 7, 8], 3), True),
        (([1, 2, 3, 4, 5], 4), False),
        (([1], 1), True),
        (([1, 1, 2, 2, 3, 3], 3), True),
        (([1, 2, 4, 5, 6, 7], 3), False),
        (([8, 10, 12], 3), False),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = is_n_straight_hand(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  is_n_straight_hand{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
