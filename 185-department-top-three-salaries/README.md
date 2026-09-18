# 185. Department Top Three Salaries

| Property | Value |
| --- | --- |
| Difficulty | Hard |
| Topics | Database |
| Date | September 18, 2026 |
| LeetCode Link | [https://leetcode.com/problems/department-top-three-salaries/](https://leetcode.com/problems/department-top-three-salaries/) |

## Intuition

The problem asks for the top three **distinct** salary levels per department. `DENSE_RANK()` partitioned by department and ordered by salary descending assigns rank 1 to the highest, rank 2 to the next distinct salary, and so on — ties share the same rank without gaps.

**Query structure:**
- The inner subquery adds `salary_rank` to every row using `DENSE_RANK() OVER (PARTITION BY departmentId ORDER BY salary DESC)`.
- The outer query joins this result to the `Department` table and filters `salary_rank <= 3` to retain only the top three salary tiers per department.
- Using `DENSE_RANK` instead of `RANK` ensures that all employees earning the same salary within a rank tier are included.

## Complexity Analysis

- **Time Complexity:** $O(n \log n)$ — sorting within each partition dominates.
- **Space Complexity:** $O(n)$ — the window function materializes all rows.
