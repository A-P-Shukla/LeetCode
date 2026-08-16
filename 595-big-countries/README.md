# 595. Big Countries

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Database |
| Date | August 16, 2026 |
| LeetCode Link | [https://leetcode.com/problems/big-countries/](https://leetcode.com/problems/big-countries/) |

## Intuition

A "big country" is one where `area >= 3,000,000` km² **or** `population >= 25,000,000`. The query simply selects the required columns with a straightforward `WHERE` clause using `OR`.

Using `OR` instead of `AND` is intentional: a country qualifies if it meets either condition. The query returns the name, population, and area of all matching rows.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — a single table scan.
- **Space Complexity:** $O(1)$ — no aggregation or sorting.
