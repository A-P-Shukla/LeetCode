# 392. Is Subsequence

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Two Pointers, String, Dynamic Programming |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/is-subsequence/](https://leetcode.com/problems/is-subsequence/) |

## Intuition

A subsequence of `t` is any subset of characters taken in order, without rearranging. We need to check whether all characters of `s` appear in `t` in the same left-to-right order.

**Two-pointer approach (C++):**
- `i` tracks our position in `s` (how many characters we've matched).
- `j` scans `t` from left to right.
- Whenever `s[i] == t[j]`, advance `i` — we matched the next required character.
- Always advance `j`.
- If `i` reaches `s.size()`, all characters of `s` were found in order — return true.

**Why greedy matching is correct:** When we find a match for `s[i]` at position `j` in `t`, we always take it rather than skipping to a later occurrence. This is optimal: taking the earliest available match leaves the most of `t` remaining for subsequent characters. Delaying a match can only shrink the remaining search space.

**Python iterator approach:** `it = iter(t)` creates an iterator over `t`. `all(c in it for c in s)` checks each character of `s` against the iterator — `c in it` advances `it` until `c` is found or exhausted. This is the same linear logic, expressed idiomatically.

**Follow-up — many queries against the same `t`:** Pre-process `t` into a dictionary mapping each character to its sorted list of positions. For each query `s`, binary search for each character's next valid position. This reduces per-query time to $O(|s| \log |t|)$ after $O(|t|)$ preprocessing.

## Complexity Analysis

- **Time Complexity:** $O(|t|)$ — we scan `t` at most once regardless of `|s|`.
- **Space Complexity:** $O(1)$ — only two integer pointers.
