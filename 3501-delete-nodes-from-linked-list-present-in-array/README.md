# 3501. Delete Nodes From Linked List Present in Array

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Hash Table, Linked List |
| Date | July 12, 2026 |
| LeetCode Link | [https://leetcode.com/problems/delete-nodes-from-linked-list-present-in-array/](https://leetcode.com/problems/delete-nodes-from-linked-list-present-in-array/) |

## Intuition

We need to remove all nodes whose values appear in the given array. Loading the array values into a hash set gives O(1) membership checks, so a single pass through the list can skip any node whose value is in the set.

**Approach:**
- Insert all values from `nums` into an `unordered_set<int>`.
- Use a dummy head node and an `ans` pointer to build the filtered list.
- Walk `curr` through the original list. If `curr->val` is not in the set, link it into the result and advance `dummy`. Always clear `dummy->next` to properly terminate the list.
- Return `ans->next`.

## Complexity Analysis

- **Time Complexity:** $O(n + m)$ — $O(n)$ to build the set from the `nums` array and $O(m)$ to traverse the linked list of length $m$.
- **Space Complexity:** $O(n)$ — the hash set holds all `n` values from `nums`.
