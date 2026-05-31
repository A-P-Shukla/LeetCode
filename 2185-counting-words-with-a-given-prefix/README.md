# 2185. Counting Words With a Given Prefix

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array, String, String Matching |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/counting-words-with-a-given-prefix/](https://leetcode.com/problems/counting-words-with-a-given-prefix/) |

## Intuition

A word has the given prefix if and only if its first `|pref|` characters exactly match `pref`. This is a straightforward linear scan with a prefix check at each word.

**Implementation details:**
- **C++:** `word.compare(0, pref.size(), pref) == 0` compares a substring of `word` starting at index 0 with length `pref.size()` against `pref`. It short-circuits as soon as a mismatch is found, so it runs in $O(|pref|)$ per word — no need to construct a substring.
- **Python:** `word.startswith(pref)` is idiomatic and equally $O(|pref|)$ per word.

**Why not a Trie:** A Trie would allow batch prefix queries efficiently, but here we have a single fixed prefix and a list of words — a linear scan is optimal and simpler.

**Edge cases handled implicitly:** If a word is shorter than `pref`, the compare/startswith call returns false without any special-casing needed.

## Complexity Analysis

- **Time Complexity:** $O(n \cdot m)$ where $n$ is the number of words and $m = |pref|$ — each word requires at most $m$ character comparisons.
- **Space Complexity:** $O(1)$ — only a counter variable.
