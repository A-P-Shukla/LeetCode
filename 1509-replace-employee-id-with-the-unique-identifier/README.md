# 1509. Replace Employee ID With The Unique Identifier

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Database |
| Date | August 16, 2026 |
| LeetCode Link | [https://leetcode.com/problems/replace-employee-id-with-the-unique-identifier/](https://leetcode.com/problems/replace-employee-id-with-the-unique-identifier/) |

## Intuition

We need to return every employee's name along with their unique ID, but not all employees may have a corresponding entry in the `EmployeeUNI` table. A `LEFT JOIN` from `Employees` to `EmployeeUNI` on the shared `id` column ensures that every employee appears in the result — those without a unique ID will simply have `NULL` in the `unique_id` column.

**Query approach:**
- `SELECT unique_id, name` — the two columns required by the output.
- `FROM Employees LEFT JOIN EmployeeUNI ON EmployeeUNI.id = Employees.id` — the left join keeps all rows from `Employees` regardless of whether a match exists in `EmployeeUNI`.

No `WHERE` clause or `GROUP BY` is needed because every employee row maps to at most one unique ID.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — a single join scan over both tables where $n$ is the total number of rows.
- **Space Complexity:** $O(n)$ — the result set holds one row per employee.
