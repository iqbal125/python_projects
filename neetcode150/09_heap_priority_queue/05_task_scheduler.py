"""
Task Scheduler  [Medium]  LeetCode #621
https://leetcode.com/problems/task-scheduler/
Pattern: Greedy / max-heap + cooldown queue

Prompt:
    A CPU must run a list of tasks, each labeled by an uppercase letter; every
    task takes one time unit. In each unit the CPU either runs one task or sits
    idle. Two runs of the SAME label must be separated by at least n units.
    Tasks may run in any order. Return the minimum number of units needed to
    finish all tasks.

Examples:
    least_interval(["A", "A", "A", "B", "B", "B"], 2) -> 8    # A B idle A B idle A B
    least_interval(["A", "C", "A", "B", "D", "B"], 1) -> 6
    least_interval(["A", "A", "A", "B", "B", "B"], 3) -> 10

Constraints:
    - 1 <= len(tasks) <= 10^4
    - tasks[i] is an uppercase letter
    - 0 <= n <= 100

Target complexity: O(len(tasks)) time, O(1) space (26 letters)
Hint: Always run the most frequent available task; park used tasks in a queue until their cooldown ends.
"""


def least_interval(tasks: list[str], n: int) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((["A", "A", "A", "B", "B", "B"], 2), 8),
        ((["A", "C", "A", "B", "D", "B"], 1), 6),
        ((["A", "A", "A", "B", "B", "B"], 3), 10),
        ((["A", "A", "A", "A", "A", "A", "B", "C", "D", "E", "F", "G"], 2), 16),
        ((["A"], 5), 1),
        ((["A", "B", "C"], 0), 3),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = least_interval(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  least_interval{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
