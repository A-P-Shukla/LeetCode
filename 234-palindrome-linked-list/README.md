# 234. Palindrome Linked List

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Linked List, Two Pointers, Stack, Recursion |
| Date | July 14, 2026 |
| LeetCode Link | [https://leetcode.com/problems/palindrome-linked-list/](https://leetcode.com/problems/palindrome-linked-list/) |

## Intuition

The solution checks for a palindrome by **reversing the second half** of the list and comparing it against the first half.

**How it works:**
1. Count the total number of nodes.
2. Walk to the midpoint: advance `mid` by `count / 2` steps. For an odd-length list this skips the exact middle node; for even it lands on the first node of the second half.
3. Reverse the second half using `reverseLL` (recursive reversal).
4. Compare `rev` (reversed second half) against `temp1` (from the head) element by element. If any values differ, return `false`; otherwise return `true`.

`reverseLL` uses the standard recursive reversal: recurse to the end, then relink: `head->next->next = head`, `head->next = nullptr`.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — one pass to count, one pass to find the midpoint, one pass to reverse, one pass to compare.
- **Space Complexity:** $O(n)$ — the recursive reversal uses $O(n/2)$ stack frames.
