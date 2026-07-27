# 217. Contains Duplicate

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array, Hash Table, Sorting |
| Date | July 27, 2026 |
| LeetCode Link | [https://leetcode.com/problems/contains-duplicate/](https://leetcode.com/problems/contains-duplicate/) |

## Intuition

The solution uses an **unordered hash map** to detect a repeated element in a single pass. As each element is encountered, the map is checked for its prior presence. If found, return `true` immediately (early exit). Otherwise, insert it into the map and continue.

This is equivalent to using an `unordered_set`, but the map also provides a count. Because the check (`mp.find(n) != mp.end()`) is done before incrementing, every element is added with count 1 on its first appearance and returns `true` on any revisit.

## Complexity Analysis

- **Time Complexity:** $O(n)$ average — each element triggers a constant-time hash map lookup and optional insert.
- **Space Complexity:** $O(n)$ — in the worst case (no duplicates), the map holds all $n$ distinct elements.
