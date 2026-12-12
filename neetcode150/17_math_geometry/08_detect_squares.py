"""
Detect Squares  [Medium]  LeetCode #2013
https://leetcode.com/problems/detect-squares/
Pattern: Hash map of point counts

Prompt:
    Design a DetectSquares class over a stream of 2D integer points:
      - add(point): store point [x, y]; duplicates are allowed and counted separately.
      - count(point): return how many ways you can pick three stored points that,
        together with the query point, form an axis-aligned square with POSITIVE area.
    Points chosen at the same coordinates but added separately count as different ways.

Examples:
    ds = DetectSquares()
    ds.add([3, 10]); ds.add([11, 2]); ds.add([3, 2])
    ds.count([11, 10]) -> 1
    ds.count([14, 8]) -> 0
    ds.add([11, 2])
    ds.count([11, 10]) -> 2

Constraints:
    - point == [x, y] with 0 <= x, y <= 1000
    - at most 3000 calls in total

Target complexity: add: O(1); count: O(number of distinct stored points); O(n) space
Hint: For each stored point that could be the diagonal opposite of the query, look up the other two corners.
"""


class DetectSquares:
    def __init__(self) -> None:
        pass

    def add(self, point: list[int]) -> None:
        pass

    def count(self, point: list[int]) -> int:
        pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        # ((ops, op_args), expected_outputs) -- replayed like LeetCode's harness
        ((["DetectSquares", "add", "add", "add", "count", "count", "add", "count"],
          [[], [[3, 10]], [[11, 2]], [[3, 2]], [[11, 10]], [[14, 8]], [[11, 2]], [[11, 10]]]),
         [None, None, None, None, 1, 0, None, 2]),
        ((["DetectSquares", "add", "add", "add", "count", "add", "count", "add", "count", "count"],
          [[], [[0, 0]], [[0, 1]], [[1, 0]], [[1, 1]], [[1, 1]], [[0, 0]], [[1, 1]], [[0, 0]], [[5, 5]]]),
         [None, None, None, None, 1, None, 1, None, 2, 0]),
        ((["DetectSquares", "count", "add", "count"],
          [[], [[1, 1]], [[1, 1]], [[1, 1]]]),
         [None, 0, None, 0]),
        ((["DetectSquares", "add", "add", "add", "add", "count", "count"],
          [[], [[5, 5]], [[3, 5]], [[3, 3]], [[7, 3]], [[5, 3]], [[5, 7]]]),
         [None, None, None, None, None, 1, 0]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            ops, op_args = args
            obj = None
            got = []
            for op, a in zip(ops, op_args):
                if op == "DetectSquares":
                    obj = DetectSquares(*a)
                    got.append(None)
                else:
                    got.append(getattr(obj, op)(*a))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  DetectSquares{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
