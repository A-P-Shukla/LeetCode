# 445. Add Two Numbers II

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Linked List, Math, Stack |
| Date | July 13, 2026 |
| LeetCode Link | [https://leetcode.com/problems/add-two-numbers-ii/](https://leetcode.com/problems/add-two-numbers-ii/) |

## Intuition

Unlike problem 2, the digits are stored in **forward order** (most significant digit first). The solution reverses both lists to convert the problem into the standard least-significant-digit-first form, then performs the same carry-based addition as problem 2.

**How it works:**
1. Reverse both `l1` and `l2` using recursive `reverseLL`.
2. Walk both reversed lists, summing digit by digit with carry tracking.
3. Each sum digit is prepended to `ans` (building the result in reverse order again).
4. Return `ans` (the carry node) or `ans->next` depending on whether a final carry exists — the result is already in the correct forward order because of the two reversals.

## Complexity Analysis

- **Time Complexity:** $O(m + n)$ — two reversals plus one addition pass.
- **Space Complexity:** $O(m + n)$ — the result list.
