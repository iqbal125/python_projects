"""
Walls and Gates  [Medium]  LeetCode #286
https://leetcode.com/problems/walls-and-gates/
Pattern: Multi-source BFS from all gates

Prompt:
    rooms is an m x n grid where -1 is a wall, 0 is a gate, and INF (2**31 - 1)
    is an empty room. Replace every empty room's value with the number of steps
    to its NEAREST gate (moving up/down/left/right, not through walls). Rooms
    that cannot reach any gate keep the value INF.
    Modify rooms IN PLACE and return nothing.

Examples:
    INF = 2**31 - 1
    rooms = [[INF,  -1,   0, INF],
             [INF, INF, INF,  -1],
             [INF,  -1, INF,  -1],
             [  0,  -1, INF, INF]]
    walls_and_gates(rooms)   # rooms becomes:
    [[3, -1, 0,  1],
     [2,  2, 1, -1],
     [1, -1, 2, -1],
     [0, -1, 3,  4]]

Constraints:
    - 1 <= m, n <= 250
    - Each cell is -1, 0 or 2**31 - 1

Target complexity: O(m * n) time, O(m * n) space
Hint: Start one BFS from every gate at once; the first time a room is reached is its shortest distance.
"""

import copy


INF = 2**31 - 1


def walls_and_gates(rooms: list[list[int]]) -> None:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[INF, -1, 0, INF], [INF, INF, INF, -1], [INF, -1, INF, -1], [0, -1, INF, INF]],),
         [[3, -1, 0, 1], [2, 2, 1, -1], [1, -1, 2, -1], [0, -1, 3, 4]]),
        (([[-1]],), [[-1]]),
        (([[INF]],), [[INF]]),
        (([[0, INF, INF], [INF, -1, INF]],), [[0, 1, 2], [1, -1, 3]]),
        (([[0, -1, INF], [INF, -1, INF]],), [[0, -1, INF], [1, -1, INF]]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            rooms = copy.deepcopy(args[0])
            ret = walls_and_gates(rooms)
            got = rooms
            ok = ret is None and got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  walls_and_gates{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
