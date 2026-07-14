# 92. Reverse Linked List II

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Linked List |
| Date | July 14, 2026 |
| LeetCode Link | [https://leetcode.com/problems/reverse-linked-list-ii/](https://leetcode.com/problems/reverse-linked-list-ii/) |

## Intuition

The solution reverses a sublist from position `left` to `right` **in-place** using a single pass, without reversing the full list and re-connecting segments.

**Algorithm (front-insertion technique):**
1. Use a `dummy` node before `head` so the node before `left` always has a predecessor (`prev`).
2. Walk `prev` to position `left - 1`; set `curr = prev->next` (the leftmost node of the sublist, which stays fixed as the eventual tail).
3. Repeat `right - left` times: pull `curr->next` out of its position and insert it immediately after `prev`. This effectively prepends each successive node to the reversed portion.

After the loop, `curr` is the rightmost node of the original sublist and `prev->next` points to the new sublist head.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — at most one full scan to reach `left`, plus `right - left` pointer operations.
- **Space Complexity:** $O(1)$ — in-place with only a constant number of extra pointers.
