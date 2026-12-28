# 1635. Number of Good Pairs

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array, Hash Table, Math, Counting |
| Date | July 24, 2026 |
| LeetCode Link | [https://leetcode.com/problems/number-of-good-pairs/](https://leetcode.com/problems/number-of-good-pairs/) |

## Intuition

A good pair `(i, j)` requires `nums[i] == nums[j]` and `i < j`. Every time we encounter a number we have seen before, it forms a new good pair with each prior occurrence. If we have already seen a value `c` times, the current occurrence adds `c` new pairs.

**Approach:**
- Maintain a `count` array indexed by value (values are in `[1, 100]`).
- For each `num`, add `count[num]` to the answer (each prior occurrence pairs with the current one), then increment `count[num]`.

The count array acts as a live tally of how many times each value has appeared so far.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — a single pass over the array.
- **Space Complexity:** $O(1)$ — the count array has a fixed size of 101.
