# 147. Insertion Sort List

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Linked List, Sorting |
| Date | July 17, 2026 |
| LeetCode Link | [https://leetcode.com/problems/insertion-sort-list/](https://leetcode.com/problems/insertion-sort-list/) |

## Intuition

The solution applies **bubble sort** semantics rather than classical insertion sort: it makes repeated passes over the list, swapping adjacent `val` fields whenever they are out of order, until a full pass requires no swap.

This avoids the complexity of pointer surgery for insertion and is easy to implement on a linked list by swapping values instead of nodes.

**How it works:**
- Each outer iteration starts with `swapped = false`.
- The inner loop walks adjacent pairs; when `current->next->val < current->val`, it swaps the values and sets `swapped = true`.
- If a full inner pass makes no swap, the list is sorted and the outer loop exits.

Note: this is $O(n^2)$ in the worst case, identical to classical insertion sort on linked lists, but slightly simpler to code.

## Complexity Analysis

- **Time Complexity:** $O(n^2)$ — up to $n$ passes of up to $n$ comparisons.
- **Space Complexity:** $O(1)$ — values are swapped in place; no extra nodes allocated.
