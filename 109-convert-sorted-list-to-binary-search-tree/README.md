# 109. Convert Sorted List to Binary Search Tree

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Linked List, Divide and Conquer, Tree, Binary Search Tree, Binary Tree |
| Date | July 10, 2026 |
| LeetCode Link | [https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree/](https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree/) |

## Intuition

Unlike the array version (problem 108), we cannot directly index the midpoint. Instead, the solution uses **slow/fast pointers** to find the middle of the list in $O(n)$ time.

**How it works:**
- `slow` and `fast` both start at `head`; `prev` tracks the node before `slow`.
- When `fast` or `fast->next` becomes `null`, `slow` is at the midpoint.
- `prev->next = nullptr` cuts the left half off; `slow->next` starts the right half.
- Recurse on the left half (`head`) and right half (`slow->next`), using `slow->val` as the root.

Edge cases: a single node returns a leaf; a `null` head returns `null`.

The slow/fast pointer naturally finds the second-of-two middle nodes for even-length lists, keeping the split balanced.

## Complexity Analysis

- **Time Complexity:** $O(n \log n)$ — finding the midpoint takes $O(n)$ and there are $O(\log n)$ levels of recursion.
- **Space Complexity:** $O(\log n)$ — recursion depth.
