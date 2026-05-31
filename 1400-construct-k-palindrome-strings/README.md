# 1400. Construct K Palindrome Strings

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Hash Table, String, Greedy, Counting |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/construct-k-palindrome-strings/](https://leetcode.com/problems/construct-k-palindrome-strings/) |

## Intuition

A palindrome can contain at most **one** character with an odd frequency (placed at the centre). Characters with even frequencies can always be split symmetrically across the two halves.

**The two conditions for feasibility:**

1. **Lower bound — `k >= oddCount`:** Each character with an odd frequency *must* be a centre of its own palindrome (it cannot be shared). So we need at least `oddCount` palindromes to absorb all odd-frequency characters. If `k < oddCount`, it is impossible.

2. **Upper bound — `k <= len(s)`:** We need at least one character per palindrome, so we cannot form more palindromes than there are characters. If `k > len(s)`, it is impossible.

**Why `oddCount <= k` is sufficient (not just necessary):** Any slack between `oddCount` and `k` can be filled by splitting even-frequency characters into individual palindromes of length 1 or 2. So as long as both bounds are satisfied, a valid construction always exists.

**Algorithm:** Count character frequencies in one pass. Count how many have odd frequency (`oddCount`). Return `oddCount <= k && k <= len(s)`.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — one pass over the string to build frequency counts.
- **Space Complexity:** $O(1)$ — a fixed array of 26 counters for the lowercase alphabet.
