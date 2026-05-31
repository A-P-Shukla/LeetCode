# 876. Middle of the Linked List

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Linked List, Two Pointers |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/middle-of-the-linked-list/](https://leetcode.com/problems/middle-of-the-linked-list/) |

## Intuition

The naive approach traverses the list once to count $n$ nodes, then traverses again to reach position $\lfloor n/2 \rfloor$ — two passes. The **slow/fast pointer** technique does it in one pass without knowing the length upfront.

**How it works:**
- `slow` advances **one node** per step.
- `fast` advances **two nodes** per step.
- The loop continues while `fast != null && fast->next != null`.
- When `fast` reaches the last node (or falls off the end), `slow` is at the middle.

**Why `slow` lands at the middle:**
After $k$ steps, `slow` is at position $k$ and `fast` is at position $2k$. For an odd-length list of size $n$, `fast` stops when $2k = n - 1$, so $k = (n-1)/2$ — exactly the middle index. For an even-length list of size $n$, `fast` stops when $2k = n$, so $k = n/2$ — the **second** of the two middle nodes. This matches the problem's requirement ("if there are two middle nodes, return the second").

**Why the loop condition is `fast && fast->next`:** `fast` jumps two nodes at a time. We need to ensure both the current node (`fast`) and the next node (`fast->next`) exist before taking the jump, otherwise we dereference null.

**Connection to other problems:** This same slow/fast pointer pattern detects cycles (141), finds cycle entries (142), and detects happy number cycles (202). Here it is used purely for position arithmetic.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — `fast` traverses the list in one pass; `slow` moves half as far.
- **Space Complexity:** $O(1)$ — only two pointer variables.
