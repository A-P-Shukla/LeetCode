# 2413. Smallest Number in Infinite Set

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Hash Table, Design, Heap (Priority Queue) |
| Date | July 22, 2026 |
| LeetCode Link | [https://leetcode.com/problems/smallest-number-in-infinite-set/](https://leetcode.com/problems/smallest-number-in-infinite-set/) |

## Intuition

The set initially contains all positive integers. We need efficient `popSmallest` and `addBack` operations. A boolean presence array tracks which numbers are currently in the set, and a pointer `i` always points to the current smallest.

**Approach:**
- `nums[1..1000]` is initialized to `true` (all numbers present); `i` starts at 1.
- `popSmallest`: record `i`, mark `nums[i] = false`, then advance `i` to the next `true` entry. Return the recorded value.
- `addBack(num)`: set `nums[num] = true`. If `num < i`, update `i = num` since `num` is now the smallest present.

The linear scan in `popSmallest` is acceptable because constraints cap values at 1000, so at most 1000 pops can occur.

## Complexity Analysis

- **Time Complexity:** `popSmallest` is $O(1000)$ amortized (the scan advances at most 1000 steps total); `addBack` is $O(1)$.
- **Space Complexity:** $O(1000)$ — the fixed-size boolean array.
