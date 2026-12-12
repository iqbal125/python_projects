"""
Find Median from Data Stream  [Hard]  LeetCode #295
https://leetcode.com/problems/find-median-from-data-stream/
Pattern: Two heaps (max-heap low half, min-heap high half)

Prompt:
    Build a MedianFinder class for a growing stream of integers:
      - MedianFinder()            start empty
      - add_num(num)              add num to the data
      - find_median() -> float    median of everything added so far (for an even
                                  count, the mean of the two middle values)

Examples:
    mf = MedianFinder()
    mf.add_num(1)
    mf.add_num(2)
    mf.find_median() -> 1.5
    mf.add_num(3)
    mf.find_median() -> 2.0

Constraints:
    - -10^5 <= num <= 10^5
    - find_median is only called after at least one add_num
    - Up to 5 * 10^4 calls

Target complexity: O(log n) add, O(1) median, O(n) space
Hint: Keep the smaller half in a max-heap and the larger half in a min-heap, balanced in size.
"""


class MedianFinder:
    def __init__(self) -> None:
        pass

    def add_num(self, num: int) -> None:
        pass

    def find_median(self) -> float:
        pass


# ---------------------------------------------------------------- tests
def _close(got: list, expected: list) -> bool:
    if len(got) != len(expected):
        return False
    for g, e in zip(got, expected):
        if e is None:
            if g is not None:
                return False
        elif g is None or abs(g - e) > 1e-5:
            return False
    return True


def run_tests() -> bool:
    # Each test replays a LeetCode-style op sequence: ops[0] constructs the object.
    tests = [
        (
            ["MedianFinder", "add_num", "add_num", "find_median", "add_num", "find_median"],
            [[], [1], [2], [], [3], []],
            [None, None, None, 1.5, None, 2.0],
        ),
        (
            ["MedianFinder", "add_num", "find_median", "add_num", "find_median", "add_num", "find_median", "add_num", "find_median", "add_num", "find_median", "add_num", "find_median"],
            [[], [5], [], [15], [], [1], [], [3], [], [-2], [], [8], []],
            [None, None, 5.0, None, 10.0, None, 5.0, None, 4.0, None, 3.0, None, 4.0],
        ),
        (
            ["MedianFinder", "add_num", "add_num", "find_median"],
            [[], [-1], [-2], []],
            [None, None, None, -1.5],
        ),
    ]
    passed = 0
    for ops, op_args, expected in tests:
        got: list = []
        try:
            obj = MedianFinder(*op_args[0])
            got.append(None)
            for op, a in zip(ops[1:], op_args[1:]):
                got.append(getattr(obj, op)(*a))
            ok = _close(got, expected)
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  {ops}")
        print(f"      args:     {op_args}")
        print(f"      got:      {got!r}")
        print(f"      expected: {expected!r}")
    print(f"\n{passed}/{len(tests)} passed")
    return passed == len(tests)


if __name__ == "__main__":
    run_tests()
