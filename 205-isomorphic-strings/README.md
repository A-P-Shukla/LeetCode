# 205. Isomorphic Strings

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Hash Table, String |
| Date | August 8, 2026 |
| LeetCode Link | [https://leetcode.com/problems/isomorphic-strings/](https://leetcode.com/problems/isomorphic-strings/) |

## Intuition

Two strings are isomorphic if each character in `s` maps to exactly one character in `t`, and that mapping is one-to-one (no two characters in `s` can map to the same character in `t`).

The solution maintains **two hash maps** to enforce both directions of the bijection:
- `sTot`: maps a character from `s` to its assigned character in `t`.
- `tTos`: maps a character from `t` back to `s`.

For each position `i`:
1. If `s[i]` already maps to something other than `t[i]`, return `false` (consistency check).
2. If `t[i]` already maps back to something other than `s[i]`, return `false` (injectivity check).
3. Otherwise, record both mappings.

A single map in one direction would miss cases like `s = "ab", t = "aa"` where two different `s` characters map to the same `t` character.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — one pass through both strings.
- **Space Complexity:** $O(1)$ — the maps contain at most 128 ASCII characters.
