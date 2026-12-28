# 3275. Minimum Number of Pushes to Type Word I

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Math, String, Greedy |
| Date | July 30, 2026 |
| LeetCode Link | [https://leetcode.com/problems/minimum-number-of-pushes-to-type-word-i/](https://leetcode.com/problems/minimum-number-of-pushes-to-type-word-i/) |

## Intuition

A phone keypad has 8 keys (2–9), each initially empty. Each letter assigned to a key requires one more push than the letter before it on the same key. To minimize total pushes, we assign the first 8 letters at cost 1 each, the next 8 at cost 2 each, and so on.

**Approach:**
- Since the word contains only distinct lowercase letters (guaranteed by the problem constraints for this variant), each letter maps to a unique key position.
- For the `i`-th letter (0-indexed), its cost is `(i / 8) + 1`.
- Sum the costs over all letters in the word.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — a single pass over the word of length $n$.
- **Space Complexity:** $O(1)$ — only a running total is maintained.
