# 1031. Add to Array-Form of Integer

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array, Math |
| Date | September 16, 2026 |
| LeetCode Link | [https://leetcode.com/problems/add-to-array-form-of-integer/](https://leetcode.com/problems/add-to-array-form-of-integer/) |

## Intuition

The array `num` represents a large integer digit by digit. Adding `k` to it is a grade-school addition: start from the least-significant digit (rightmost) and work left, adding the corresponding digit of `k` and any carry from the previous position.

**Approach:**
- Traverse `num` from right to left. At each position, add `k % 10` (the current digit of `k`) plus any `carry`, update `num[i]`, recompute the carry, and shift `k /= 10`.
- Once the loop ends, `k` and/or `carry` may still be non-zero (the result has more digits than `num`). Keep prepending the remaining digits to the front of the array.

The key insight is treating `k` itself as a stream of digits rather than converting the whole array to a number, which avoids integer overflow for large arrays.

## Complexity Analysis

- **Time Complexity:** $O(n + \log_{10} k)$ — we scan all `n` digits of `num` and may prepend up to $\log_{10} k$ extra digits.
- **Space Complexity:** $O(1)$ extra (beyond the output), since we modify `num` in place and only prepend when necessary.
