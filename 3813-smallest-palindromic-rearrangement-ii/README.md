# 3813. Smallest Palindromic Rearrangement II

| Property | Value |
| --- | --- |
| Difficulty | Hard |
| Topics | String, Greedy, Math, Combinatorics |
| Date | July 30, 2026 |
| LeetCode Link | [https://leetcode.com/problems/smallest-palindromic-rearrangement-ii/](https://leetcode.com/problems/smallest-palindromic-rearrangement-ii/) |

## Intuition

A palindrome is determined by its left half (and an optional middle character). The right half is the mirror of the left. So finding the `k`-th smallest palindrome rearrangement reduces to finding the `k`-th lexicographically smallest permutation of the half-frequency multiset.

**Approach:**
1. Compute character frequencies. Each character with frequency `f` contributes `f/2` to the half and at most one character with an odd frequency goes in the middle.
2. Use `countways(half)` — a multinomial coefficient — to count how many distinct permutations of the current half exist. If this total is less than `k`, return `""` (fewer than `k` palindromes exist).
3. Build the left half greedily, position by position: for each position, try placing the smallest available character, count how many permutations still exist with that character placed. If `count >= k`, fix this character; otherwise subtract `count` from `k` and try the next character.
4. The palindrome is `left + mid + reverse(left)`.

The `nCr` helper computes binomial coefficients with an early-exit cap at 1,000,001 to avoid overflow.

## Complexity Analysis

- **Time Complexity:** $O(L \cdot 26^2)$ — for each of the $L = |s|/2$ positions, we try up to 26 characters and each `countways` call iterates over 26 entries.
- **Space Complexity:** $O(26)$ — the frequency arrays are fixed size.
