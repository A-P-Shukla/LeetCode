# 82. Remove Duplicates from Sorted List II

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Linked List, Two Pointers |
| Date | August 21, 2026 |
| LeetCode Link | [https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/](https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/) |

## Intuition

The solution uses a **hash map** to count occurrences of each value in a first pass, then removes all nodes whose value appeared more than once in a second pass.

**Two-pass approach:**
1. Walk the list and build `hashmap`: each value maps to `-1` (seen once) or `1` (seen more than once).
2. Walk again with a `dummy` node and `prev` pointer: skip any node where `hashmap[val] == 1`; otherwise advance `prev`.

Using `dummy->next = head` avoids special-casing deletion of the head node.

**Trade-off vs. one-pass:** A one-pass in-place approach using sorted order is possible (skip consecutive duplicates), but this two-pass hash map solution works for unsorted lists as well and is straightforward to follow.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — two linear scans.
- **Space Complexity:** $O(n)$ — the hash map stores one entry per distinct value.
