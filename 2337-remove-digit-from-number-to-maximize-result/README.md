# 2337. Remove Digit From Number to Maximize Result

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | String, Greedy, Simulation |
| Date | August 01, 2026 |
| LeetCode Link | [https://leetcode.com/problems/remove-digit-from-number-to-maximize-result/](https://leetcode.com/problems/remove-digit-from-number-to-maximize-result/) |

## Intuition

We try removing each occurrence of `digit` in the string and keep the lexicographically largest result. Because all candidates have the same length, lexicographic order matches numeric order.

**Approach:**
- Iterate through every index `i` where `number[i] == digit`.
- Form the candidate string `number.substr(0, i) + number.substr(i + 1)` (the number with that occurrence removed).
- Track and return the lexicographically largest candidate seen.

The number of occurrences of `digit` is at most `n`, so the total work is proportional to `n²` in the worst case, which is fine for the given constraints.

## Complexity Analysis

- **Time Complexity:** $O(n^2)$ — up to $n$ candidates, each formed in $O(n)$.
- **Space Complexity:** $O(n)$ — each candidate string is length $n - 1$.
