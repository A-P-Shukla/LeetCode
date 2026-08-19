# 1002. Maximum Width Ramp

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Stack, Monotonic Stack |
| Date | August 19, 2026 |
| LeetCode Link | [https://leetcode.com/problems/maximum-width-ramp/](https://leetcode.com/problems/maximum-width-ramp/) |

## Intuition

A ramp is a pair `(i, j)` where `i < j` and `nums[i] <= nums[j]`. The width is `j - i`. The solution uses a **monotonic decreasing stack** as a preprocessed candidate set.

**Phase 1 — build the stack:** Scan left to right; push index `i` only if it is smaller than all previously pushed values. This gives a stack of candidates for the left endpoint: a strictly decreasing subsequence of values. The left endpoint of any maximum-width ramp must come from this set (a larger `nums[i]` with the same or smaller index would dominate it).

**Phase 2 — scan from right:** Walk `j` from right to left. For each `j`, pop indices from the stack while `nums[stack.top()] <= nums[j]`, updating `ans = max(ans, j - stack.top())`. Scanning from right ensures the largest `j - i` is found first for each stack entry.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — each index is pushed and popped at most once.
- **Space Complexity:** $O(n)$ — the stack.
