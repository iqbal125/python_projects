"""
Network Delay Time  [Medium]  LeetCode #743
https://leetcode.com/problems/network-delay-time/
Pattern: Dijkstra's shortest paths

Prompt:
    A network has n nodes labeled 1..n. times[i] = [u, v, w] is a DIRECTED edge:
    a signal takes w time to go from u to v. A signal is sent from node k.
    Return the minimum time until every node has received it, or -1 if some
    node can never receive it.

Examples:
    network_delay_time([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2) -> 2
    network_delay_time([[1, 2, 1]], 2, 1) -> 1
    network_delay_time([[1, 2, 1]], 2, 2) -> -1

Constraints:
    - 1 <= k <= n <= 100
    - 1 <= len(times) <= 6000, 0 <= w <= 100
    - No duplicate (u, v) pairs, u != v

Target complexity: O(E log V) time, O(V + E) space
Hint: Run Dijkstra from k; the answer is the largest shortest-path distance (if all nodes were reached).
"""


def network_delay_time(times: list[list[int]], n: int, k: int) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2), 2),
        (([[1, 2, 1]], 2, 1), 1),
        (([[1, 2, 1]], 2, 2), -1),
        (([[1, 2, 1], [2, 3, 2], [1, 3, 4]], 3, 1), 3),
        (([[1, 2, 1], [2, 1, 3]], 2, 2), 3),
        (([[1, 2, 0]], 2, 1), 0),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = network_delay_time(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  network_delay_time{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
