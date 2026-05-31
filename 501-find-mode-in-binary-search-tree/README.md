# 501. Find Mode in Binary Search Tree

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Tree, Depth-First Search, Binary Search Tree |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/find-mode-in-binary-search-tree/](https://leetcode.com/problems/find-mode-in-binary-search-tree/) |

## Intuition

In a BST, **inorder traversal** (left → root → right) visits values in non-decreasing sorted order. This means all occurrences of any value are visited consecutively — exactly the property we need to count runs without a hash map.

**Single-pass inorder with run tracking:**
Maintain:
- `prev` — the last visited node (to detect value changes).
- `curCount` — length of the current run.
- `maxCount` — length of the longest run seen so far.
- `result` — the list of modes.

At each node:
- If `prev` exists and `prev->val == node->val`: extend the current run (`curCount++`).
- Otherwise: start a new run (`curCount = 1`).
- If `curCount > maxCount`: update `maxCount` and **reset** `result` to contain only the current value.
- If `curCount == maxCount`: **append** the current value to `result` (tied mode).

**Why we reset instead of accumulate:** When a new run exceeds the previous maximum, all previously recorded modes are no longer valid. Resetting `result` at that point avoids a second pass to filter the list.

**Why $O(1)$ extra space:** We never build a frequency map. The only overhead is four variables — `prev`, `curCount`, `maxCount`, and the output list (which is excluded from space analysis per convention).

## Complexity Analysis

- **Time Complexity:** $O(n)$ — each node is visited exactly once during inorder traversal.
- **Space Complexity:** $O(h)$ — the implicit recursion stack, where $h$ is the tree height. Worst case $O(n)$ for a skewed tree; $O(\log n)$ for a balanced one.
