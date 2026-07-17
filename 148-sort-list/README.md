# 148. Sort List

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Linked List, Two Pointers, Divide and Conquer, Sorting, Merge Sort |
| Date | July 17, 2026 |
| LeetCode Link | [https://leetcode.com/problems/sort-list/](https://leetcode.com/problems/sort-list/) |

## Intuition

The solution applies **merge sort** to the linked list. Finding the midpoint uses the slow/fast pointer technique: when `fast` (which starts at `head->next`) reaches the end, `slow` is at the last node of the first half. Setting `slow->next = nullptr` splits the list at the midpoint.

The two halves are sorted recursively, then merged with `mergeTwoLists` — a standard recursive merge that picks the smaller head at each step and recurses on the remainder.

**Why merge sort for linked lists?** Unlike arrays, there is no random access, so quicksort's partition is awkward. Merge sort only needs forward traversal and pointer relinking, making it the natural $O(n \log n)$ choice.

## Complexity Analysis

- **Time Complexity:** $O(n \log n)$ — $\log n$ levels of splitting, each level processes all $n$ nodes.
- **Space Complexity:** $O(\log n)$ — recursion stack depth.
