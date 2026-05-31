# 1. Two Sum

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array, Hash Table |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/two-sum/](https://leetcode.com/problems/two-sum/) |

## Intuition

The accepted solution uses a **brute-force nested loop**: for every pair of indices `(i, j)` where `i < j`, check whether `nums[i] + nums[j] == target`. The first pair that satisfies the condition is returned.

This avoids using any auxiliary data structure and is straightforward to reason about:
1. Outer loop over `i` from `0` to `n-2`.
2. Inner loop over `j` from `i+1` to `n-1`.
3. If the sum of the two elements equals `target`, return `{i, j}`.
4. Because the problem guarantees exactly one solution exists, we will always find and return a pair before exhausting the loops.

## Complexity Analysis

- **Time Complexity:** $O(n^2)$ — the inner loop runs $O(n)$ times for each of the $O(n)$ outer-loop iterations, giving up to $\binom{n}{2}$ pair checks.
- **Space Complexity:** $O(1)$ — no extra data structures; only the two loop-index variables are used.
