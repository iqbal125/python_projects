"""
Cheapest Flights Within K Stops  [Medium]  LeetCode #787
https://leetcode.com/problems/cheapest-flights-within-k-stops/
Pattern: Bellman-Ford limited to k + 1 rounds

Prompt:
    There are n cities (0..n-1) and directed flights [from, to, price]. Return
    the cheapest price to travel from src to dst using AT MOST k stops (k
    intermediate cities, i.e. at most k + 1 flights). Return -1 if no such
    route exists.

Examples:
    find_cheapest_price(4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1) -> 700
    find_cheapest_price(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1) -> 200
    find_cheapest_price(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0) -> 500

Constraints:
    - 1 <= n <= 100, 0 <= len(flights) <= n * (n - 1) / 2
    - 1 <= price <= 10^4, no duplicate flights
    - 0 <= src, dst, k < n, src != dst

Target complexity: O(k * E) time, O(n) space
Hint: Relax all edges k + 1 times, each round reading from a COPY of the previous round's prices.
"""


def find_cheapest_price(n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1), 700),
        ((3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1), 200),
        ((3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0), 500),
        ((3, [[0, 1, 100]], 0, 2, 1), -1),
        ((4, [[0, 1, 1], [0, 2, 5], [1, 2, 1], [2, 3, 1]], 0, 3, 1), 6),
        ((4, [[0, 1, 1], [0, 2, 5], [1, 2, 1], [2, 3, 1]], 0, 3, 2), 3),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = find_cheapest_price(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  find_cheapest_price{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
