# 1961. Check If String Is a Prefix of Array

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array, Two Pointers, String |
| Date | 2026-12-19 |
| LeetCode Link | https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/ |

## Intuition & Approach

The problem requires verifying if string `s` can be formed by concatenating the first `k` strings from the array `words` in order.

### Suboptimal Approach Analysis:
1. **Naive approach**: Iterate through `words`, build a running concatenation string, and compare it with `s` at each step. This works but has unnecessary overhead due to string concatenation cost (O(n²) worst-case due to string mutation).
2. **Alternative**: Concatenate all `words` first and then check if `s` is a prefix of the concatenated string. This fails because we need to ensure `s` matches *exactly* the concatenation of the *first k words*, not just any prefix of the concatenation.

### Optimal Strategy:
Instead of building the entire concatenation, simulate the process by:
1. Maintaining a pointer `i` over string `s`
2. Iterating through `words`
3. For each word `w`:
   - Check if remaining characters in `s` start with `w`
   - If not, return `false`
   - If yes, advance pointer `i` by `len(w)`
   - If pointer reaches end of `s`, return `true`
4. After processing all words, return `false` (we couldn't match the entire `s`)

This approach:
- Avoids string concatenation overhead
- Uses two-pointer technique (one over `s`, implicit one over `words`)
- Allows early termination when mismatches occur

## Complexity Analysis

- **Time Complexity**: O(n) where n is the length of string `s`
  - In the worst case, we examine each character in `s` exactly once
  - Each character comparison is O(1)
  - String slicing or substring matching in Python is O(len substring), but we use index tracking for efficiency

- **Space Complexity**: O(1)
  - Only using constant extra space for pointers and counters
  - No additional data structures proportional to input size