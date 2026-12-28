# 1988. Minimize Maximum Pair Sum in Array

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Two Pointers, Greedy, Sorting |
| Date | September 30, 2026 |
| LeetCode Link | [https://leetcode.com/problems/minimize-maximum-pair-sum-in-array/](https://leetcode.com/problems/minimize-maximum-pair-sum-in-array/) |

## Intuition

To minimize the maximum pair sum, we should pair the largest element with the smallest, the second-largest with the second-smallest, and so on. This greedy strategy spreads the burden evenly and prevents any single pair from becoming disproportionately large.

**Approach:**
- Sort the array.
- Use two pointers `i = 0` and `j = n - 1`, converging toward the middle.
- At each step compute `nums[i] + nums[j]`, update the running maximum, then advance `i` and retreat `j`.
- Return the maximum pair sum after all pairs are processed.

## Complexity Analysis

- **Time Complexity:** $O(n \log n)$ — dominated by sorting.
- **Space Complexity:** $O(1)$ extra — the sort is in place and only two integer pointers are used.
