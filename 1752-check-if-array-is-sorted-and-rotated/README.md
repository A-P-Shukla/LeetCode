# 1752. Check if Array Is Sorted and Rotated

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/check-if-array-is-sorted-and-rotated/](https://leetcode.com/problems/check-if-array-is-sorted-and-rotated/) |

## Intuition

A sorted array that has been rotated will have at most **one descent** when viewed as a circular sequence (including the wrap-around from the last element back to the first). If there are zero descents the array is already sorted (rotation by 0). If there is exactly one descent it is a valid rotation. Two or more descents means it cannot be a rotation of a sorted array.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — single pass.
- **Space Complexity:** $O(1)$.
