# 1046. Max Consecutive Ones III

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Binary Search, Sliding Window, Prefix Sum |
| Date | August 19, 2026 |
| LeetCode Link | [https://leetcode.com/problems/max-consecutive-ones-iii/](https://leetcode.com/problems/max-consecutive-ones-iii/) |

## Intuition

We want the longest subarray that contains at most `k` zeros (since we can flip up to `k` zeros to ones). A sliding window naturally models this constraint.

**Approach:**
- Maintain a window `[i, j]` and a `zeroCount` tracking zeros inside it.
- Expand `j` rightward each step. If `nums[j] == 0`, increment `zeroCount`.
- When `zeroCount > k`, shrink the window from the left by advancing `i` until `zeroCount <= k` again.
- At every step, `j - i + 1` is the current valid window length; track the maximum.

The window never needs to shrink below the best size seen so far, so the two-pointer scan is linear.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — each of the `n` elements is added and removed from the window at most once.
- **Space Complexity:** $O(1)$ — only a handful of integer variables are used.
