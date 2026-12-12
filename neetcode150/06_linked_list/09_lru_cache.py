"""
LRU Cache  [Medium]  LeetCode #146
https://leetcode.com/problems/lru-cache/
Pattern: Hash map + doubly linked list

Prompt:
    Design a cache with a fixed capacity that evicts the least recently used key:

    LRUCache(capacity)  -> create an empty cache holding at most `capacity` keys
    get(key)            -> return key's value, or -1 if it isn't cached; counts as a use
    put(key, value)     -> insert or update key; counts as a use. If adding a new key makes
                           the cache exceed capacity, evict the least recently used key.

    get and put must both run in O(1) average time. (Try it without OrderedDict - build
    the linked list yourself.)

Examples:
    ops  = ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
    args = [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]
    ->     [None, None, None, 1, None, -1, None, -1, 3, 4]

Constraints:
    - 1 <= capacity <= 3000
    - 0 <= key <= 10^4
    - 0 <= value <= 10^5
    - At most 2 * 10^5 calls to get and put

Target complexity: O(1) per operation, O(capacity) space
Hint: The dict finds a node in O(1); a doubly linked list moves it to the front or evicts in O(1).
"""


class LRUCache:
    def __init__(self, capacity: int) -> None:
        pass

    def get(self, key: int) -> int:
        pass

    def put(self, key: int, value: int) -> None:
        pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    # Each case replays LeetCode-style operations: ops[0] constructs the object,
    # every later op calls that method with the matching args.
    cases = [
        (
            ['LRUCache', 'put', 'put', 'get', 'put', 'get', 'put', 'get', 'get', 'get'],
            [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]],
            [None, None, None, 1, None, -1, None, -1, 3, 4],
        ),
        (
            ['LRUCache', 'put', 'get', 'put', 'get', 'get'],
            [[1], [2, 1], [2], [3, 2], [2], [3]],
            [None, None, 1, None, -1, 2],
        ),
        (
            ['LRUCache', 'put', 'put', 'put', 'put', 'get', 'get'],
            [[2], [2, 1], [1, 1], [2, 3], [4, 1], [1], [2]],
            [None, None, None, None, None, -1, 3],
        ),
        (
            ['LRUCache', 'get', 'put', 'get', 'put', 'put', 'get', 'get'],
            [[2], [2], [2, 6], [1], [1, 5], [1, 2], [1], [2]],
            [None, -1, None, -1, None, None, 2, 6],
        ),
    ]
    passed = 0
    for ops, args, expected in cases:
        try:
            obj = LRUCache(*args[0])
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
