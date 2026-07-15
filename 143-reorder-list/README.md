# 143. Reorder List

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Linked List, Two Pointers, Stack, Recursion |
| Date | July 15, 2026 |
| LeetCode Link | [https://leetcode.com/problems/reorder-list/](https://leetcode.com/problems/reorder-list/) |

## Intuition

The target order is $L_0 \to L_n \to L_1 \to L_{n-1} \to \ldots$, which requires efficiently accessing nodes from the end. The solution uses a **stack** to give O(1) access to nodes in reverse order.

**Algorithm:**
1. Push all nodes onto a stack.
2. The number of insertions needed is `size / 2` (for an even-length list this interleaves all; for odd, the middle node stays in place).
3. Each iteration: pop the top node (`topNode`), save `curr->next`, redirect `curr->next = topNode`, `topNode->next = temp`, then advance `curr = temp`.
4. After the loop, set `curr->next = nullptr` to terminate the list (the remaining tail is now reachable via the original pointers and would create a cycle without this).

## Complexity Analysis

- **Time Complexity:** $O(n)$ — one pass to fill the stack, one pass for the interleave.
- **Space Complexity:** $O(n)$ — the stack holds all $n$ nodes.
