# 577. Employee Bonus

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Database |
| Date | August 21, 2026 |
| LeetCode Link | [https://leetcode.com/problems/employee-bonus/](https://leetcode.com/problems/employee-bonus/) |

## Intuition

The problem asks for employees whose bonus is less than 1000, **including those with no bonus at all**. A `LEFT JOIN` from `Employee` to `Bonus` retains all employees regardless of whether they have a matching row in `Bonus`.

**Query logic:**
- `LEFT JOIN Bonus b ON e.empId = b.empId` — employees without a bonus row get `NULL` for `bonus`.
- `WHERE bonus < 1000 OR bonus IS NULL` — selects employees with a small bonus or no bonus entry.

Using `INNER JOIN` would silently drop employees not present in `Bonus`, producing the wrong result.

## Complexity Analysis

- **Time Complexity:** $O(n \log n)$ — joining and filtering the two tables.
- **Space Complexity:** $O(n)$ — the join output.
