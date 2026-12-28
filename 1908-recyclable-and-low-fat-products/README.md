# 1908. Recyclable and Low Fat Products

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Database |
| Date | August 16, 2026 |
| LeetCode Link | [https://leetcode.com/problems/recyclable-and-low-fat-products/](https://leetcode.com/problems/recyclable-and-low-fat-products/) |

## Intuition

We want all products that satisfy both conditions simultaneously: `low_fats = 'Y'` and `recyclable = 'Y'`. A simple `WHERE` clause with both predicates joined by `AND` filters the table to exactly those rows.

**Query approach:**
- `SELECT product_id` — only the product identifier is requested.
- `FROM Products` — the single table that contains both flag columns.
- `WHERE low_fats = 'Y' AND recyclable = 'Y'` — retains only rows where both flags are set.

No joins, aggregations, or subqueries are needed.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — a single sequential scan of the `Products` table.
- **Space Complexity:** $O(k)$ — the result set holds $k$ matching product IDs.
