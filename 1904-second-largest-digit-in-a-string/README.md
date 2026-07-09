# 1796. Second Largest Digit in a String

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | String |
| Date | July 9, 2026 |
| LeetCode Link | [https://leetcode.com/problems/second-largest-digit-in-a-string/](https://leetcode.com/problems/second-largest-digit-in-a-string/) |

## Intuition

Scan the string once while tracking the largest and second-largest distinct digits. When a digit exceeds the maximum, move the old maximum into second place; otherwise update second place only for a distinct larger digit.

## Complexity Analysis

- **Time Complexity:** O(n) — inspect each character once.
- **Space Complexity:** O(1) — keep two digit values.
