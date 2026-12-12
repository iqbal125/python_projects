"""
Backtracking

When to use (signals in the problem statement):
    - "Return ALL subsets / permutations / combinations / partitions"
    - "Generate all valid ..." (parentheses, N-Queens placements, palindrome partitions)
    - Constraint satisfaction / search in a grid (Word Search, Sudoku)
    - Small n (typically n <= 20) -- output size itself is exponential
Core idea:
    DFS over a decision tree. At each node: CHOOSE an option (append to path),
    EXPLORE recursively, then UNCHOOSE (pop) to restore state for the next option.
    Record a copy of the path when it forms a valid answer. PRUNE branches that
    can't lead to a valid answer as early as possible.
Complexity: subsets O(n * 2^n), permutations O(n * n!), combinations O(k * C(n, k))
Common pitfalls:
    - Appending `path` instead of `path[:]` (all answers end up as the same list)
    - Duplicates in input: sort first, then skip nums[i] == nums[i-1] at the same depth
    - Reusing elements: recurse with i (reuse allowed) vs i + 1 (each used once)
Practice (NeetCode 150): Subsets, Combination Sum, Permutations, Subsets II,
    Combination Sum II, Word Search, Palindrome Partitioning,
    Letter Combinations of a Phone Number, N-Queens, Generate Parentheses
"""


# ---------------------------------------------------------------------------
# TEMPLATE: choose / explore / unchoose
# ---------------------------------------------------------------------------
def backtrack_template(candidates: list[int]) -> list[list[int]]:
    result: list[list[int]] = []
    path: list[int] = []

    def backtrack(start: int) -> None:
        result.append(path[:])                # 1. record (here: every node is an answer)
        for i in range(start, len(candidates)):
            # (prune here: `continue`/`break` if candidates[i] can't work)
            path.append(candidates[i])        # 2. CHOOSE
            backtrack(i + 1)                  # 3. EXPLORE (i + 1: each item used once)
            path.pop()                        # 4. UNCHOOSE (restore state)

    backtrack(0)
    return result


def subsets(nums: list[int]) -> list[list[int]]:
    return backtrack_template(nums)


# ---------------------------------------------------------------------------
# Example applications
# ---------------------------------------------------------------------------
def subsets_with_dup(nums: list[int]) -> list[list[int]]:
    """Dedup: sort, then skip equal values at the same recursion depth."""
    nums = sorted(nums)
    result, path = [], []

    def backtrack(start: int) -> None:
        result.append(path[:])
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:   # same value already tried here
                continue
            path.append(nums[i])
            backtrack(i + 1)
            path.pop()

    backtrack(0)
    return result


def permutations(nums: list[int]) -> list[list[int]]:
    """Order matters: loop over ALL items each level, track used ones."""
    result, path = [], []
    used = [False] * len(nums)

    def backtrack() -> None:
        if len(path) == len(nums):
            result.append(path[:])
            return
        for i, x in enumerate(nums):
            if used[i]:
                continue
            used[i] = True; path.append(x)
            backtrack()
            used[i] = False; path.pop()

    backtrack()
    return result


def combine(n: int, k: int) -> list[list[int]]:
    """Combinations of size k from 1..n, pruning when not enough numbers remain."""
    result, path = [], []

    def backtrack(start: int) -> None:
        if len(path) == k:
            result.append(path[:])
            return
        need = k - len(path)
        for x in range(start, n - need + 2):  # prune: leave room for `need` numbers
            path.append(x)
            backtrack(x + 1)
            path.pop()

    backtrack(1)
    return result


def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    """Unlimited reuse -> recurse with i (not i + 1). Sorted -> break early."""
    candidates = sorted(candidates)
    result, path = [], []

    def backtrack(start: int, remaining: int) -> None:
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:     # prune: all later ones are bigger too
                break
            path.append(candidates[i])
            backtrack(i, remaining - candidates[i])
            path.pop()

    backtrack(0, target)
    return result


def generate_parentheses(n: int) -> list[str]:
    """Constraint pruning: open < n to add '(', close < open to add ')'."""
    result, path = [], []

    def backtrack(open_: int, close: int) -> None:
        if len(path) == 2 * n:
            result.append("".join(path))
            return
        if open_ < n:
            path.append("("); backtrack(open_ + 1, close); path.pop()
        if close < open_:
            path.append(")"); backtrack(open_, close + 1); path.pop()

    backtrack(0, 0)
    return result


if __name__ == "__main__":
    from itertools import combinations as it_comb, permutations as it_perm
    assert sorted(subsets([1, 2, 3])) == sorted(
        [list(c) for r in range(4) for c in it_comb([1, 2, 3], r)])
    assert len(subsets(list(range(5)))) == 32
    assert sorted(subsets_with_dup([1, 2, 2])) == [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]
    assert permutations([1, 2, 3]) == [list(p) for p in it_perm([1, 2, 3])]
    assert combine(4, 2) == [list(c) for c in it_comb(range(1, 5), 2)]
    assert combination_sum([2, 3, 6, 7], 7) == [[2, 2, 3], [7]]
    assert combination_sum([2, 3, 5], 8) == [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
    assert generate_parentheses(3) == ["((()))", "(()())", "(())()", "()(())", "()()()"]
    print("18_backtracking.py: all examples passed")
