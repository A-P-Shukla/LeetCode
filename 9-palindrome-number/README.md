# 9. Palindrome Number

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Math |
| Date | August 7, 2026 |
| LeetCode Link | [https://leetcode.com/problems/palindrome-number/](https://leetcode.com/problems/palindrome-number/) |

## Intuition

A negative number is never a palindrome (the minus sign breaks symmetry), so the function returns `false` immediately for `x < 0`.

For non-negative integers, the solution reverses the entire number digit by digit and compares the reversed value to the original. `rn` is accumulated as `rn = rn * 10 + (og % 10)` while dividing `og` by 10 each step. `rn` is `long long` to avoid overflow for large inputs.

If the reversed number equals `x`, the number reads the same forwards and backwards.

## Complexity Analysis

- **Time Complexity:** $O(\log_{10} x)$ — the loop executes once per digit.
- **Space Complexity:** $O(1)$ — only two integer variables are used.
