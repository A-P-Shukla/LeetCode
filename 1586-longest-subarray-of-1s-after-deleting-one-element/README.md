# 1586. Longest Subarray of 1's After Deleting One Element

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Dynamic Programming, Sliding Window |
| Date | August 19, 2026 |
| LeetCode Link | [https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/](https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/) |

## Intuition

Deleting exactly one element means we remove one position from the array. The longest run of 1s we can form is the best pair of consecutive 1-runs separated by a single 0 (or the entire array minus one element if it is all 1s).

**Approach:**
- Scan the array and collect run lengths of consecutive 1s into a `temp` vector. Each time a 0 is encountered, the current run ends and a new one begins.
- If the array contains no 0s (`temp.size() == 1`), we must delete one of the 1s, so the answer is `n - 1`.
- Otherwise, iterate through adjacent pairs in `temp` and return the maximum sum `temp[i] + temp[i+1]`. Adjacent runs are separated by exactly one 0, and deleting that 0 merges the two runs.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — a single linear scan to build `temp`, then one more pass over `temp`.
- **Space Complexity:** $O(n)$ — `temp` holds at most $\lceil n/2 \rceil$ run lengths.
