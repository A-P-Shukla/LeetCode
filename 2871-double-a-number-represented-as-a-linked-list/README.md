# 2871. Double a Number Represented as a Linked List

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Linked List, Math, Stack |
| Date | July 16, 2026 |
| LeetCode Link | [https://leetcode.com/problems/double-a-number-represented-as-a-linked-list/](https://leetcode.com/problems/double-a-number-represented-as-a-linked-list/) |

## Intuition

Doubling a number means multiplying each digit by 2 and propagating carries from least significant to most significant digit. The list stores digits in most-significant-first order, so we reverse it, perform the multiplication with carry from the head, then reverse it back.

**Approach:**
- Reverse the list so the least significant digit is first.
- Walk the reversed list: for each node, compute `newValue = val * 2 + carry`, set `val = newValue % 10`, update `carry = newValue / 10`.
- If a carry remains after the last node, append a new node with that carry value.
- Reverse the list again to restore the most-significant-first order.

The `reverseLL` helper performs a standard recursive in-place reversal.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — two reversal passes and one multiplication pass, each $O(n)$.
- **Space Complexity:** $O(n)$ — the recursive reversal uses $O(n)$ call stack space.
