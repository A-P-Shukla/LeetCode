# 1850. Minimum Length of String After Deleting Similar Ends

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Two Pointers, String |
| Date | September 30, 2026 |
| LeetCode Link | [https://leetcode.com/problems/minimum-length-of-string-after-deleting-similar-ends/](https://leetcode.com/problems/minimum-length-of-string-after-deleting-similar-ends/) |

## Intuition

We repeatedly remove any prefix and suffix that share the same character, as long as both ends match. Two pointers from opposite ends capture this greedy deletion cleanly.

**Approach:**
- Use left pointer `i` and right pointer `j`.
- While `i < j` and `s[i] == s[j]`:
  - Record the matching character `ch`.
  - Advance `i` rightward past all consecutive occurrences of `ch`.
  - Move `j` leftward past all consecutive occurrences of `ch`.
- Return `j - i + 1`, the length of the remaining substring.

The inner while loops skip all copies of the matched character on each side, handling the case where the prefix or suffix contains multiple identical characters.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — each character is visited at most once by either pointer.
- **Space Complexity:** $O(1)$ — only two integer pointers and a character variable are used.
