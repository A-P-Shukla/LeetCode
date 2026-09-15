# 345. Reverse Vowels of a String

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Two Pointers, String |
| Date | September 15, 2026 |
| LeetCode Link | [https://leetcode.com/problems/reverse-vowels-of-a-string/](https://leetcode.com/problems/reverse-vowels-of-a-string/) |

## Intuition

The solution uses **two pointers** that scan inward from both ends of the string, skipping non-vowels and swapping when both pointers land on vowels.

**How it works:**
- `i` starts at index 0, `j` at `n - 1`.
- Advance `i` rightward while `s[i]` is not a vowel.
- Advance `j` leftward while `s[j]` is not a vowel.
- When both point at vowels, swap them and move both pointers inward.
- Stop when `i >= j`.

The helper `isVowel` checks both uppercase and lowercase vowels to handle mixed-case inputs correctly.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — each pointer moves at most $n$ positions total.
- **Space Complexity:** $O(1)$ — in-place swaps on the string.
