# 2256. Minimum Average Difference
| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Prefix Sum |
| Date | 2026-12-08 |
| LeetCode Link | https://leetcode.com/problems/minimum-average-difference/ |

Intuition & Approach
- The definition of average difference for index *i* involves two disjoint segments: the prefix `[0 … i]` and the suffix `[i+1 … n‑1]`. Both averages are integer division (floor).  
- Directly recomputing sums for each *i* would be O(n²) and therefore infeasible for n up to 10⁵.  
- A classic way to obtain sum of any prefix or suffix in O(1) is to store the **total sum** of the array and maintain a running **prefix sum** while scanning once.  
- For a given index *i*:
    * `left_sum = prefix_sum` (sum of first i+1 elements)
    * `left_avg = left_sum / (i+1)`
    * `right_sum = total_sum - left_sum`
    * `right_cnt = n - i - 1`
    * `right_avg = right_sum / right_cnt` if `right_cnt > 0` else `0` (the problem defines the average of an empty suffix as 0)
    * `diff = |left_avg - right_avg|`
- While scanning, keep the smallest `diff` seen and the smallest index achieving it.  
- This yields a single linear pass, O(n) time, O(1) extra space.

Why sub‑optimal approaches fail
- Re‑computing the suffix sum for each index via a nested loop leads to O(n²) time, exceeding the 10⁵ limit.
- Storing all prefix sums in an auxiliary array is unnecessary because only the most recent prefix sum is required; a single variable suffices, saving memory.

Complexity Analysis
- **Time Complexity:** O(n) – one pass to compute the total sum, a second pass to evaluate each index using constant‑time arithmetic.
- **Space Complexity:** O(1) – only a few 64‑bit integers are stored; no additional containers proportional to n are allocated.