# 11. Container With Most Water

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Two Pointers, Greedy |
| Date | August 19, 2026 |
| LeetCode Link | [https://leetcode.com/problems/container-with-most-water/](https://leetcode.com/problems/container-with-most-water/) |

## Intuition

The area of water between lines `l` and `r` is `min(height[l], height[r]) * (r - l)`. The **two-pointer** technique finds the maximum area in a single pass.

**Why moving the shorter line is optimal:**
- The width decreases by 1 with each step regardless of which pointer moves.
- Moving the taller line cannot increase the area: the new height is still bounded by the shorter line, and the width has shrunk.
- Moving the shorter line might find a taller line, which could compensate for the reduced width.
- Therefore, always advance the pointer at the shorter line.

The loop terminates when `l` and `r` meet, having considered all candidate pairs that could produce the maximum.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — each pointer moves at most $n$ times.
- **Space Complexity:** $O(1)$ — only two pointer variables and a running maximum.
