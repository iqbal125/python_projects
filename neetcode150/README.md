# NeetCode 150 — Practice

Each file has a paraphrased prompt, examples, constraints, target complexity, a one-line hint,
a starter function (`pass`), and built-in tests.

```powershell
python neetcode150/01_arrays_hashing/03_two_sum.py
```

Stubs print `FAIL` until you implement them; you're done when every case prints `PASS`.
Study the matching pattern in [`../dsa_patterns/`](../dsa_patterns/) first if a category is new to you.

Tip: solve in a copy or a branch, or `git stash` your answers, if you want to redo problems from scratch later.

## 01. Arrays & Hashing (9)

| ✓ | # | Problem | Difficulty | Pattern |
|---|---|---|---|---|
| ☐ | 217 | [Contains Duplicate](01_arrays_hashing/01_contains_duplicate.py) | Easy | Hash set (seen-before check) |
| ☐ | 242 | [Valid Anagram](01_arrays_hashing/02_valid_anagram.py) | Easy | Frequency count (hash map / fixed array) |
| ☐ | 1 | [Two Sum](01_arrays_hashing/03_two_sum.py) | Easy | Hash map (complement lookup) |
| ☐ | 49 | [Group Anagrams](01_arrays_hashing/04_group_anagrams.py) | Medium | Hash map keyed by a canonical signature |
| ☐ | 347 | [Top K Frequent Elements](01_arrays_hashing/05_top_k_frequent_elements.py) | Medium | Frequency count + bucket sort (or heap) |
| ☐ | 271 | [Encode and Decode Strings](01_arrays_hashing/06_encode_and_decode_strings.py) | Medium | Length-prefix encoding |
| ☐ | 238 | [Product of Array Except Self](01_arrays_hashing/07_product_of_array_except_self.py) | Medium | Prefix / suffix products |
| ☐ | 36 | [Valid Sudoku](01_arrays_hashing/08_valid_sudoku.py) | Medium | Hash sets per row / column / 3x3 box |
| ☐ | 128 | [Longest Consecutive Sequence](01_arrays_hashing/09_longest_consecutive_sequence.py) | Medium | Hash set (only start from sequence beginnings) |

## 02. Two Pointers (5)

| ✓ | # | Problem | Difficulty | Pattern |
|---|---|---|---|---|
| ☐ | 125 | [Valid Palindrome](02_two_pointers/01_valid_palindrome.py) | Easy | Two pointers (converging) |
| ☐ | 167 | [Two Sum II - Input Array Is Sorted](02_two_pointers/02_two_sum_ii_input_array_is_sorted.py) | Medium | Two pointers (converging) |
| ☐ | 15 | [3Sum](02_two_pointers/03_3sum.py) | Medium | Sort + two pointers |
| ☐ | 11 | [Container With Most Water](02_two_pointers/04_container_with_most_water.py) | Medium | Two pointers (greedy shrink) |
| ☐ | 42 | [Trapping Rain Water](02_two_pointers/05_trapping_rain_water.py) | Hard | Two pointers with running maxima (or prefix/suffix max) |

## 03. Sliding Window (6)

| ✓ | # | Problem | Difficulty | Pattern |
|---|---|---|---|---|
| ☐ | 121 | [Best Time to Buy and Sell Stock](03_sliding_window/01_best_time_to_buy_and_sell_stock.py) | Easy | Sliding window / running minimum |
| ☐ | 3 | [Longest Substring Without Repeating Characters](03_sliding_window/02_longest_substring_without_repeating_characters.py) | Medium | Sliding window + hash set/map |
| ☐ | 424 | [Longest Repeating Character Replacement](03_sliding_window/03_longest_repeating_character_replacement.py) | Medium | Sliding window + letter counts |
| ☐ | 567 | [Permutation in String](03_sliding_window/04_permutation_in_string.py) | Medium | Fixed-size sliding window + letter counts |
| ☐ | 76 | [Minimum Window Substring](03_sliding_window/05_minimum_window_substring.py) | Hard | Variable sliding window + need/have counts |
| ☐ | 239 | [Sliding Window Maximum](03_sliding_window/06_sliding_window_maximum.py) | Hard | Monotonic deque |

## 04. Stack (7)

| ✓ | # | Problem | Difficulty | Pattern |
|---|---|---|---|---|
| ☐ | 20 | [Valid Parentheses](04_stack/01_valid_parentheses.py) | Easy | Stack |
| ☐ | 155 | [Min Stack](04_stack/02_min_stack.py) | Medium | Stack with auxiliary minimum tracking |
| ☐ | 150 | [Evaluate Reverse Polish Notation](04_stack/03_evaluate_reverse_polish_notation.py) | Medium | Stack |
| ☐ | 22 | [Generate Parentheses](04_stack/04_generate_parentheses.py) | Medium | Backtracking (stack of open counts) |
| ☐ | 739 | [Daily Temperatures](04_stack/05_daily_temperatures.py) | Medium | Monotonic stack |
| ☐ | 853 | [Car Fleet](04_stack/06_car_fleet.py) | Medium | Sort by position + monotonic stack of arrival times |
| ☐ | 84 | [Largest Rectangle in Histogram](04_stack/07_largest_rectangle_in_histogram.py) | Hard | Monotonic increasing stack |

## 05. Binary Search (7)

| ✓ | # | Problem | Difficulty | Pattern |
|---|---|---|---|---|
| ☐ | 704 | [Binary Search](05_binary_search/01_binary_search.py) | Easy | Binary search |
| ☐ | 74 | [Search a 2D Matrix](05_binary_search/02_search_a_2d_matrix.py) | Medium | Binary search over a virtually flattened matrix |
| ☐ | 875 | [Koko Eating Bananas](05_binary_search/03_koko_eating_bananas.py) | Medium | Binary search on the answer |
| ☐ | 153 | [Find Minimum in Rotated Sorted Array](05_binary_search/04_find_minimum_in_rotated_sorted_array.py) | Medium | Binary search (rotated array) |
| ☐ | 33 | [Search in Rotated Sorted Array](05_binary_search/05_search_in_rotated_sorted_array.py) | Medium | Binary search (identify the sorted half) |
| ☐ | 981 | [Time Based Key-Value Store](05_binary_search/06_time_based_key_value_store.py) | Medium | Hash map + binary search |
| ☐ | 4 | [Median of Two Sorted Arrays](05_binary_search/07_median_of_two_sorted_arrays.py) | Hard | Binary search on a partition |

## 06. Linked List (11)

| ✓ | # | Problem | Difficulty | Pattern |
|---|---|---|---|---|
| ☐ | 206 | [Reverse Linked List](06_linked_list/01_reverse_linked_list.py) | Easy | Iterative pointer reversal |
| ☐ | 21 | [Merge Two Sorted Lists](06_linked_list/02_merge_two_sorted_lists.py) | Easy | Dummy head + two pointers |
| ☐ | 143 | [Reorder List](06_linked_list/03_reorder_list.py) | Medium | Find middle + reverse second half + interleave |
| ☐ | 19 | [Remove Nth Node From End of List](06_linked_list/04_remove_nth_node_from_end_of_list.py) | Medium | Two pointers with a fixed gap |
| ☐ | 138 | [Copy List with Random Pointer](06_linked_list/05_copy_list_with_random_pointer.py) | Medium | Hash map from original node to its copy |
| ☐ | 2 | [Add Two Numbers](06_linked_list/06_add_two_numbers.py) | Medium | Linked-list traversal with carry |
| ☐ | 141 | [Linked List Cycle](06_linked_list/07_linked_list_cycle.py) | Easy | Fast & slow pointers (Floyd) |
| ☐ | 287 | [Find the Duplicate Number](06_linked_list/08_find_the_duplicate_number.py) | Medium | Fast & slow pointers on an implicit linked list |
| ☐ | 146 | [LRU Cache](06_linked_list/09_lru_cache.py) | Medium | Hash map + doubly linked list |
| ☐ | 23 | [Merge k Sorted Lists](06_linked_list/10_merge_k_sorted_lists.py) | Hard | Min-heap (or divide & conquer pairwise merging) |
| ☐ | 25 | [Reverse Nodes in k-Group](06_linked_list/11_reverse_nodes_in_k_group.py) | Hard | In-place reversal of fixed-size groups |

## 07. Trees (15)

| ✓ | # | Problem | Difficulty | Pattern |
|---|---|---|---|---|
| ☐ | 226 | [Invert Binary Tree](07_trees/01_invert_binary_tree.py) | Easy | Tree DFS / BFS (swap children) |
| ☐ | 104 | [Maximum Depth of Binary Tree](07_trees/02_maximum_depth_of_binary_tree.py) | Easy | Tree DFS (recursive height) |
| ☐ | 543 | [Diameter of Binary Tree](07_trees/03_diameter_of_binary_tree.py) | Easy | Tree DFS (height + global best) |
| ☐ | 110 | [Balanced Binary Tree](07_trees/04_balanced_binary_tree.py) | Easy | Tree DFS (bottom-up height check) |
| ☐ | 100 | [Same Tree](07_trees/05_same_tree.py) | Easy | Tree DFS (parallel traversal) |
| ☐ | 572 | [Subtree of Another Tree](07_trees/06_subtree_of_another_tree.py) | Easy | Tree DFS + same-tree check |
| ☐ | 235 | [Lowest Common Ancestor of a Binary Search Tree](07_trees/07_lowest_common_ancestor_of_a_bst.py) | Medium | BST property walk |
| ☐ | 102 | [Binary Tree Level Order Traversal](07_trees/08_binary_tree_level_order_traversal.py) | Medium | BFS (queue, level by level) |
| ☐ | 199 | [Binary Tree Right Side View](07_trees/09_binary_tree_right_side_view.py) | Medium | BFS (last node per level) |
| ☐ | 1448 | [Count Good Nodes in Binary Tree](07_trees/10_count_good_nodes_in_binary_tree.py) | Medium | Tree DFS (carry running max) |
| ☐ | 98 | [Validate Binary Search Tree](07_trees/11_validate_binary_search_tree.py) | Medium | Tree DFS (min/max bounds) |
| ☐ | 230 | [Kth Smallest Element in a BST](07_trees/12_kth_smallest_element_in_a_bst.py) | Medium | BST in-order traversal |
| ☐ | 105 | [Construct Binary Tree from Preorder and Inorder Traversal](07_trees/13_construct_binary_tree_from_preorder_and_inorder_traversal.py) | Medium | Recursion + hash map of inorder indices |
| ☐ | 124 | [Binary Tree Maximum Path Sum](07_trees/14_binary_tree_maximum_path_sum.py) | Hard | Tree DFS (best downward gain + global best) |
| ☐ | 297 | [Serialize and Deserialize Binary Tree](07_trees/15_serialize_and_deserialize_binary_tree.py) | Hard | Preorder DFS with null markers (or BFS) |

## 08. Tries (3)

| ✓ | # | Problem | Difficulty | Pattern |
|---|---|---|---|---|
| ☐ | 208 | [Implement Trie (Prefix Tree)](08_tries/01_implement_trie.py) | Medium | Trie (dict of children + end flag) |
| ☐ | 211 | [Design Add and Search Words Data Structure](08_tries/02_design_add_and_search_words.py) | Medium | Trie + DFS for wildcards |
| ☐ | 212 | [Word Search II](08_tries/03_word_search_ii.py) | Hard | Trie + backtracking DFS on grid |

## 09. Heap / Priority Queue (7)

| ✓ | # | Problem | Difficulty | Pattern |
|---|---|---|---|---|
| ☐ | 703 | [Kth Largest Element in a Stream](09_heap_priority_queue/01_kth_largest_element_in_a_stream.py) | Easy | Min-heap of size k |
| ☐ | 1046 | [Last Stone Weight](09_heap_priority_queue/02_last_stone_weight.py) | Easy | Max-heap simulation |
| ☐ | 973 | [K Closest Points to Origin](09_heap_priority_queue/03_k_closest_points_to_origin.py) | Medium | Heap (or quickselect) by squared distance |
| ☐ | 215 | [Kth Largest Element in an Array](09_heap_priority_queue/04_kth_largest_element_in_an_array.py) | Medium | Min-heap of size k (or quickselect) |
| ☐ | 621 | [Task Scheduler](09_heap_priority_queue/05_task_scheduler.py) | Medium | Greedy / max-heap + cooldown queue |
| ☐ | 355 | [Design Twitter](09_heap_priority_queue/06_design_twitter.py) | Medium | Hash maps + heap merge of recent tweets |
| ☐ | 295 | [Find Median from Data Stream](09_heap_priority_queue/07_find_median_from_data_stream.py) | Hard | Two heaps (max-heap low half, min-heap high half) |

## 10. Backtracking (9)

| ✓ | # | Problem | Difficulty | Pattern |
|---|---|---|---|---|
| ☐ | 78 | [Subsets](10_backtracking/01_subsets.py) | Medium | Backtracking (include / exclude) |
| ☐ | 39 | [Combination Sum](10_backtracking/02_combination_sum.py) | Medium | Backtracking (reuse allowed, non-decreasing index) |
| ☐ | 46 | [Permutations](10_backtracking/03_permutations.py) | Medium | Backtracking (used set / swapping) |
| ☐ | 90 | [Subsets II](10_backtracking/04_subsets_ii.py) | Medium | Backtracking + sort to skip duplicates |
| ☐ | 40 | [Combination Sum II](10_backtracking/05_combination_sum_ii.py) | Medium | Backtracking + sort to skip duplicates |
| ☐ | 79 | [Word Search](10_backtracking/06_word_search.py) | Medium | Backtracking DFS on grid |
| ☐ | 131 | [Palindrome Partitioning](10_backtracking/07_palindrome_partitioning.py) | Medium | Backtracking over cut positions |
| ☐ | 17 | [Letter Combinations of a Phone Number](10_backtracking/08_letter_combinations_of_a_phone_number.py) | Medium | Backtracking (one digit per level) |
| ☐ | 51 | [N-Queens](10_backtracking/09_n_queens.py) | Hard | Backtracking with column / diagonal sets |

## 11. Graphs (13)

| ✓ | # | Problem | Difficulty | Pattern |
|---|---|---|---|---|
| ☐ | 200 | [Number of Islands](11_graphs/01_number_of_islands.py) | Medium | Grid DFS / BFS flood fill |
| ☐ | 133 | [Clone Graph](11_graphs/02_clone_graph.py) | Medium | DFS / BFS with old -> new hash map |
| ☐ | 695 | [Max Area of Island](11_graphs/03_max_area_of_island.py) | Medium | Grid DFS returning area |
| ☐ | 417 | [Pacific Atlantic Water Flow](11_graphs/04_pacific_atlantic_water_flow.py) | Medium | Multi-source DFS/BFS from both oceans |
| ☐ | 130 | [Surrounded Regions](11_graphs/05_surrounded_regions.py) | Medium | Border DFS (mark safe cells, flip the rest) |
| ☐ | 994 | [Rotting Oranges](11_graphs/06_rotting_oranges.py) | Medium | Multi-source BFS (minutes = BFS levels) |
| ☐ | 286 | [Walls and Gates](11_graphs/07_walls_and_gates.py) | Medium | Multi-source BFS from all gates |
| ☐ | 207 | [Course Schedule](11_graphs/08_course_schedule.py) | Medium | Cycle detection (DFS colors or Kahn's topological sort) |
| ☐ | 210 | [Course Schedule II](11_graphs/09_course_schedule_ii.py) | Medium | Topological sort (Kahn's BFS or DFS postorder) |
| ☐ | 684 | [Redundant Connection](11_graphs/10_redundant_connection.py) | Medium | Union-Find |
| ☐ | 323 | [Number of Connected Components in an Undirected Graph](11_graphs/11_number_of_connected_components.py) | Medium | Union-Find (or DFS) |
| ☐ | 261 | [Graph Valid Tree](11_graphs/12_graph_valid_tree.py) | Medium | Union-Find / DFS (connected + no cycle) |
| ☐ | 127 | [Word Ladder](11_graphs/13_word_ladder.py) | Hard | BFS over words (wildcard pattern buckets) |

## 12. Advanced Graphs (6)

| ✓ | # | Problem | Difficulty | Pattern |
|---|---|---|---|---|
| ☐ | 332 | [Reconstruct Itinerary](12_advanced_graphs/01_reconstruct_itinerary.py) | Hard | Eulerian path (Hierholzer's algorithm) |
| ☐ | 1584 | [Min Cost to Connect All Points](12_advanced_graphs/02_min_cost_to_connect_all_points.py) | Medium | Minimum spanning tree (Prim's with a heap) |
| ☐ | 743 | [Network Delay Time](12_advanced_graphs/03_network_delay_time.py) | Medium | Dijkstra's shortest paths |
| ☐ | 778 | [Swim in Rising Water](12_advanced_graphs/04_swim_in_rising_water.py) | Hard | Dijkstra / min-heap on max elevation along the path |
| ☐ | 269 | [Alien Dictionary](12_advanced_graphs/05_alien_dictionary.py) | Hard | Topological sort on letter-order edges |
| ☐ | 787 | [Cheapest Flights Within K Stops](12_advanced_graphs/06_cheapest_flights_within_k_stops.py) | Medium | Bellman-Ford limited to k + 1 rounds |

## 13. 1-D Dynamic Programming (12)

| ✓ | # | Problem | Difficulty | Pattern |
|---|---|---|---|---|
| ☐ | 70 | [Climbing Stairs](13_1d_dynamic_programming/01_climbing_stairs.py) | Easy | 1D DP (Fibonacci recurrence) |
| ☐ | 746 | [Min Cost Climbing Stairs](13_1d_dynamic_programming/02_min_cost_climbing_stairs.py) | Easy | 1D DP (min of two previous states) |
| ☐ | 198 | [House Robber](13_1d_dynamic_programming/03_house_robber.py) | Medium | 1D DP (take / skip) |
| ☐ | 213 | [House Robber II](13_1d_dynamic_programming/04_house_robber_ii.py) | Medium | 1D DP (split circular array into two linear runs) |
| ☐ | 5 | [Longest Palindromic Substring](13_1d_dynamic_programming/05_longest_palindromic_substring.py) | Medium | Expand around center |
| ☐ | 647 | [Palindromic Substrings](13_1d_dynamic_programming/06_palindromic_substrings.py) | Medium | Expand around center (counting) |
| ☐ | 91 | [Decode Ways](13_1d_dynamic_programming/07_decode_ways.py) | Medium | 1D DP (one-digit / two-digit transitions) |
| ☐ | 322 | [Coin Change](13_1d_dynamic_programming/08_coin_change.py) | Medium | 1D DP (unbounded knapsack, minimise count) |
| ☐ | 152 | [Maximum Product Subarray](13_1d_dynamic_programming/09_maximum_product_subarray.py) | Medium | 1D DP (track running max and min) |
| ☐ | 139 | [Word Break](13_1d_dynamic_programming/10_word_break.py) | Medium | 1D DP over prefixes |
| ☐ | 300 | [Longest Increasing Subsequence](13_1d_dynamic_programming/11_longest_increasing_subsequence.py) | Medium | 1D DP / patience sorting with binary search |
| ☐ | 416 | [Partition Equal Subset Sum](13_1d_dynamic_programming/12_partition_equal_subset_sum.py) | Medium | 0/1 knapsack (subset sum) |

## 14. 2-D Dynamic Programming (11)

| ✓ | # | Problem | Difficulty | Pattern |
|---|---|---|---|---|
| ☐ | 62 | [Unique Paths](14_2d_dynamic_programming/01_unique_paths.py) | Medium | 2D grid DP |
| ☐ | 1143 | [Longest Common Subsequence](14_2d_dynamic_programming/02_longest_common_subsequence.py) | Medium | 2D DP over two strings |
| ☐ | 309 | [Best Time to Buy and Sell Stock with Cooldown](14_2d_dynamic_programming/03_best_time_to_buy_and_sell_stock_with_cooldown.py) | Medium | State machine DP (hold / sold / rest) |
| ☐ | 518 | [Coin Change II](14_2d_dynamic_programming/04_coin_change_ii.py) | Medium | Unbounded knapsack (count combinations) |
| ☐ | 494 | [Target Sum](14_2d_dynamic_programming/05_target_sum.py) | Medium | DP over reachable sums (or subset-sum transform) |
| ☐ | 97 | [Interleaving String](14_2d_dynamic_programming/06_interleaving_string.py) | Medium | 2D DP over two string prefixes |
| ☐ | 329 | [Longest Increasing Path in a Matrix](14_2d_dynamic_programming/07_longest_increasing_path_in_a_matrix.py) | Hard | DFS + memoization on a grid |
| ☐ | 115 | [Distinct Subsequences](14_2d_dynamic_programming/08_distinct_subsequences.py) | Hard | 2D DP over two strings |
| ☐ | 72 | [Edit Distance](14_2d_dynamic_programming/09_edit_distance.py) | Medium | 2D DP (Levenshtein distance) |
| ☐ | 312 | [Burst Balloons](14_2d_dynamic_programming/10_burst_balloons.py) | Hard | Interval DP (choose the LAST balloon burst in a range) |
| ☐ | 10 | [Regular Expression Matching](14_2d_dynamic_programming/11_regular_expression_matching.py) | Hard | 2D DP / memoized recursion |

## 15. Greedy (8)

| ✓ | # | Problem | Difficulty | Pattern |
|---|---|---|---|---|
| ☐ | 53 | [Maximum Subarray](15_greedy/01_maximum_subarray.py) | Medium | Kadane's algorithm |
| ☐ | 55 | [Jump Game](15_greedy/02_jump_game.py) | Medium | Greedy (furthest reach) |
| ☐ | 45 | [Jump Game II](15_greedy/03_jump_game_ii.py) | Medium | Greedy BFS by levels (window of reachable indices) |
| ☐ | 134 | [Gas Station](15_greedy/04_gas_station.py) | Medium | Greedy (reset start when tank goes negative) |
| ☐ | 846 | [Hand of Straights](15_greedy/05_hand_of_straights.py) | Medium | Greedy with counts (always start from the smallest card) |
| ☐ | 1899 | [Merge Triplets to Form Target Triplet](15_greedy/06_merge_triplets_to_form_target_triplet.py) | Medium | Greedy filtering |
| ☐ | 763 | [Partition Labels](15_greedy/07_partition_labels.py) | Medium | Greedy with last-occurrence map |
| ☐ | 678 | [Valid Parenthesis String](15_greedy/08_valid_parenthesis_string.py) | Medium | Greedy range of open counts |

## 16. Intervals (6)

| ✓ | # | Problem | Difficulty | Pattern |
|---|---|---|---|---|
| ☐ | 57 | [Insert Interval](16_intervals/01_insert_interval.py) | Medium | Interval sweep (before / overlap / after) |
| ☐ | 56 | [Merge Intervals](16_intervals/02_merge_intervals.py) | Medium | Sort by start, then sweep |
| ☐ | 435 | [Non-overlapping Intervals](16_intervals/03_non_overlapping_intervals.py) | Medium | Greedy (keep the interval that ends earliest) |
| ☐ | 252 | [Meeting Rooms](16_intervals/04_meeting_rooms.py) | Easy | Sort by start, check neighbours |
| ☐ | 253 | [Meeting Rooms II](16_intervals/05_meeting_rooms_ii.py) | Medium | Sweep line / min-heap of end times |
| ☐ | 1851 | [Minimum Interval to Include Each Query](16_intervals/06_minimum_interval_to_include_each_query.py) | Hard | Sort queries offline + min-heap by interval size |

## 17. Math & Geometry (8)

| ✓ | # | Problem | Difficulty | Pattern |
|---|---|---|---|---|
| ☐ | 48 | [Rotate Image](17_math_geometry/01_rotate_image.py) | Medium | Matrix transpose + reverse rows |
| ☐ | 54 | [Spiral Matrix](17_math_geometry/02_spiral_matrix.py) | Medium | Boundary shrinking simulation |
| ☐ | 73 | [Set Matrix Zeroes](17_math_geometry/03_set_matrix_zeroes.py) | Medium | Use first row/column as markers |
| ☐ | 202 | [Happy Number](17_math_geometry/04_happy_number.py) | Easy | Cycle detection (hash set or fast/slow pointers) |
| ☐ | 66 | [Plus One](17_math_geometry/05_plus_one.py) | Easy | Digit arithmetic with carry |
| ☐ | 50 | [Pow(x, n)](17_math_geometry/06_pow_x_n.py) | Medium | Fast exponentiation (binary exponent) |
| ☐ | 43 | [Multiply Strings](17_math_geometry/07_multiply_strings.py) | Medium | Grade-school multiplication with a digit array |
| ☐ | 2013 | [Detect Squares](17_math_geometry/08_detect_squares.py) | Medium | Hash map of point counts |

## 18. Bit Manipulation (7)

| ✓ | # | Problem | Difficulty | Pattern |
|---|---|---|---|---|
| ☐ | 136 | [Single Number](18_bit_manipulation/01_single_number.py) | Easy | XOR cancellation |
| ☐ | 191 | [Number of 1 Bits](18_bit_manipulation/02_number_of_1_bits.py) | Easy | Bit tricks (n & (n - 1) clears the lowest set bit) |
| ☐ | 338 | [Counting Bits](18_bit_manipulation/03_counting_bits.py) | Easy | DP on bits (reuse answers for smaller numbers) |
| ☐ | 190 | [Reverse Bits](18_bit_manipulation/04_reverse_bits.py) | Easy | Bit-by-bit shifting |
| ☐ | 268 | [Missing Number](18_bit_manipulation/05_missing_number.py) | Easy | XOR or Gauss sum |
| ☐ | 371 | [Sum of Two Integers](18_bit_manipulation/06_sum_of_two_integers.py) | Medium | Bitwise addition (XOR for sum, AND+shift for carry) with 32-bit masking |
| ☐ | 7 | [Reverse Integer](18_bit_manipulation/07_reverse_integer.py) | Medium | Digit popping with overflow check |
