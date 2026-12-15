"""
Top K Frequent Elements  [Medium]  LeetCode #347
https://leetcode.com/problems/top-k-frequent-elements/
Pattern: Frequency count + bucket sort (or heap)

Prompt:
    Given a list of integers `nums` and an integer `k`, return the `k` values that occur
    most often. The answer is guaranteed to be unique. Any order is fine.

Examples:
    top_k_frequent([1, 1, 1, 2, 2, 3], 2) -> [1, 2]
    top_k_frequent([1], 1) -> [1]

Constraints:
    - 1 <= len(nums) <= 10^5
    - -10^4 <= nums[i] <= 10^4
    - 1 <= k <= number of distinct values
    - The set of top-k values is unique

Target complexity: O(n) time, O(n) space (beat O(n log n))
Hint: A count can never exceed len(nums), so you can bucket values by their count.
"""

# iterate over array 
# build freq count 

# iterate over the dict 
# find the highest count of key 

# iterate over the freq dict, do a compare on the k -1  index, if lower append to back if higher add to front 


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    freq = {}

    for i in nums:
        freq[i] = freq.get(i, 0) + 1
    
    freq_highest = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    print(freq_highest)

    highest_count = []
    j = 0

    while j < k:
        highest_count.append(freq_highest[j][0])
        j += 1 
    
    return highest_count
    


    




# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 1, 1, 2, 2, 3], 2), [1, 2]),
        (([1], 1), [1]),
        (([4, 4, 4, 5, 5, 6, 6, 6, 6], 2), [4, 6]),
        (([-1, -1, 2], 1), [-1]),
        (([3, 0, 1, 0], 1), [0]),
        (([5, 3, 1, 1, 1, 3, 73, 1], 2), [1, 3]),
        (([1, 1, 1, 2, 3, 3], 2), [1, 3]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = top_k_frequent(*args)
            ok = got is not None and sorted(got) == sorted(expected)
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  top_k_frequent{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
