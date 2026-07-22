# 290. Word Pattern

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Hash Table, String |
| Date | July 22, 2026 |
| LeetCode Link | [https://leetcode.com/problems/word-pattern/](https://leetcode.com/problems/word-pattern/) |

## Intuition

The problem is equivalent to checking a **bijection** between pattern characters and words: each pattern character maps to exactly one word, and no two different characters map to the same word.

**Algorithm:**
1. Split `s` into words using `stringstream` with `' '` as delimiter.
2. If `pattern.size() != word count`, return `false` immediately.
3. Walk position by position. Use `mp` (word → char) for the forward mapping and `st` (char already assigned) for the reverse direction check:
   - If the word is new and the character is unassigned, record both.
   - If either mapping is already set but doesn't match the current pair, return `false`.

Using a set for the reverse direction (rather than a second map) is sufficient because we only need to know whether a character has already been assigned; the forward map `mp` holds the actual assignment.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — one pass over the words.
- **Space Complexity:** $O(w)$ — where $w$ is the number of distinct words.
