"""
Kth Largest Element in a Stream  [Easy]  LeetCode #703
https://leetcode.com/problems/kth-largest-element-in-a-stream/
Pattern: Min-heap of size k

Prompt:
    Build a KthLargest class that tracks the k-th largest value in a growing
    stream of numbers (k-th largest in sorted order, duplicates count):
      - KthLargest(k, nums)   start with the given numbers
      - add(val) -> int       add val to the stream, then return the current
                              k-th largest value

Examples:
    kl = KthLargest(3, [4, 5, 8, 2])
    kl.add(3) -> 4
    kl.add(5) -> 5
    kl.add(10) -> 5
    kl.add(9) -> 8
    kl.add(4) -> 8

Constraints:
    - 1 <= k <= 10^4, 0 <= len(nums) <= 10^4
    - When add is called there are at least k numbers in the stream
    - -10^4 <= values <= 10^4

Target complexity: O(log k) per add, O(k) space
Hint: Keep only the k largest values in a min-heap; its top is the answer.
"""


class KthLargest:
    def __init__(self, k: int, nums: list[int]) -> None:
        pass

    def add(self, val: int) -> int:
        pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    # Each test replays a LeetCode-style op sequence: ops[0] constructs the object.
    tests = [
        (
            ["KthLargest", "add", "add", "add", "add", "add"],
            [[3, [4, 5, 8, 2]], [3], [5], [10], [9], [4]],
            [None, 4, 5, 5, 8, 8],
        ),
        (
            ["KthLargest", "add", "add", "add", "add", "add"],
            [[1, []], [-3], [-2], [-4], [0], [4]],
            [None, -3, -2, -2, 0, 4],
        ),
        (
            ["KthLargest", "add", "add", "add", "add"],
            [[4, [7, 7, 7, 7, 8, 3]], [2], [10], [9], [9]],
            [None, 7, 7, 7, 8],
        ),
    ]
    passed = 0
    for ops, op_args, expected in tests:
        got: list = []
        try:
            obj = KthLargest(*op_args[0])
            got.append(None)
            for op, a in zip(ops[1:], op_args[1:]):
                got.append(getattr(obj, op)(*a))
            ok = got == expected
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
