# 584. Find Customer Referee

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Database |
| Date | August 16, 2026 |
| LeetCode Link | [https://leetcode.com/problems/find-customer-referee/](https://leetcode.com/problems/find-customer-referee/) |

## Intuition

The problem asks for customers **not referred by customer 2**, which includes customers referred by someone else and customers with no referrer (`NULL`).

The condition `referee_id != '2' OR referee_id IS NULL` handles both cases:
- `!= '2'` catches customers referred by a different person.
- `IS NULL` catches customers with no referrer, since `NULL != 2` evaluates to `NULL` (not `TRUE`) in SQL, so `NULL` rows would be excluded without the explicit `IS NULL` check.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — a full table scan.
- **Space Complexity:** $O(1)$ — no aggregation or sorting.
