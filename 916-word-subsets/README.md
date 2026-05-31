# 916. Word Subsets

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Hash Table, String |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/word-subsets/](https://leetcode.com/problems/word-subsets/) |

## Intuition

Word `a` is a subset of word `b` if every character in `a` appears in `b` at least as many times. A word in `words1` is **universal** if it is a superset of every word in `words2`.

**Naive approach:** For each word in `words1`, check it against every word in `words2`. This is $O(|words1| \times |words2|)$ — too slow.

**Key insight — merge `words2` into a single requirement:**
Instead of checking `words2` word by word, precompute a single `need[26]` array: for each character, `need[c]` is the **maximum** frequency of `c` across all words in `words2`.

**Why element-wise maximum is correct:** A word in `words1` must simultaneously satisfy the frequency requirements of *every* word in `words2`. If `words2` contains `"a"` (needs 1 'a') and `"aa"` (needs 2 'a's), the combined requirement is 2 'a's — the max, not the sum. Taking the maximum merges all requirements into a single check.

**Algorithm:**
1. Build `need[26]` in one pass over `words2`.
2. For each word in `words1`, compute its frequency array `freq[26]`. If `freq[i] >= need[i]` for all `i`, the word is universal — add it to the result.

This reduces `words1` checking to a single comparison per word instead of `|words2|` comparisons.

## Complexity Analysis

- **Time Complexity:** $O(A + B)$ where $A$ and $B$ are the total number of characters in `words1` and `words2` respectively.
- **Space Complexity:** $O(1)$ — two fixed-size arrays of 26 integers; the output list is not counted.
