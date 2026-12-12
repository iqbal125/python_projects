"""
Min Stack  [Medium]  LeetCode #155
https://leetcode.com/problems/min-stack/
Pattern: Stack with auxiliary minimum tracking

Prompt:
    Implement a `MinStack` class where every operation runs in O(1) time:

    MinStack()     -> create an empty stack
    push(val)      -> push val onto the stack
    pop()          -> remove the top element
    top()          -> return the top element
    get_min()      -> return the smallest element currently in the stack

    pop, top and get_min are only ever called on a non-empty stack. (LeetCode names the
    last method getMin; here it's snake_case.)

Examples:
    ops  = ["MinStack", "push", "push", "push", "get_min", "pop", "top", "get_min"]
    args = [[], [-2], [0], [-3], [], [], [], []]
    ->     [None, None, None, None, -3, None, 0, -2]

Constraints:
    - -2^31 <= val <= 2^31 - 1
    - At most 3 * 10^4 calls in total

Target complexity: O(1) per operation, O(n) space
Hint: Next to every value, remember what the minimum was at the moment it was pushed.
"""


class MinStack:
    def __init__(self) -> None:
        pass

    def push(self, val: int) -> None:
        pass

    def pop(self) -> None:
        pass

    def top(self) -> int:
        pass

    def get_min(self) -> int:
        pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    # Each case replays LeetCode-style operations: ops[0] constructs the object,
    # every later op calls that method with the matching args.
    cases = [
        (
            ['MinStack', 'push', 'push', 'push', 'get_min', 'pop', 'top', 'get_min'],
            [[], [-2], [0], [-3], [], [], [], []],
            [None, None, None, None, -3, None, 0, -2],
        ),
        (
            ['MinStack', 'push', 'push', 'push', 'get_min', 'pop', 'get_min'],
            [[], [0], [1], [0], [], [], []],
            [None, None, None, None, 0, None, 0],
        ),
        (
            ['MinStack', 'push', 'top', 'get_min', 'push', 'get_min', 'pop', 'get_min', 'top'],
            [[], [5], [], [], [3], [], [], [], []],
            [None, None, 5, 5, None, 3, None, 5, 5],
        ),
        (
            ['MinStack', 'push', 'push', 'push', 'get_min', 'pop', 'get_min', 'pop', 'get_min'],
            [[], [2], [2], [1], [], [], [], [], []],
            [None, None, None, None, 1, None, 2, None, 2],
        ),
    ]
    passed = 0
    for ops, args, expected in cases:
        try:
            obj = MinStack(*args[0])
            got = [None]
            for op, a in zip(ops[1:], args[1:]):
                got.append(getattr(obj, op)(*a))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  {ops}")
        print(f"      args:     {args}")
        print(f"      got:      {got!r}")
        print(f"      expected: {expected!r}")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
