# 1319. Unique Number of Occurrences

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array, Hash Table |
| Date | July 20, 2026 |
| LeetCode Link | [https://leetcode.com/problems/unique-number-of-occurrences/](https://leetcode.com/problems/unique-number-of-occurrences/) |

## Intuition

We need to check that no two distinct values appear the same number of times. The approach is to count frequencies and then verify all those counts are distinct.

**Approach:**
- Use a frequency array of size 2001 (values range from −1000 to 1000, shifted by 1000 as the index).
- Sort the frequency array and scan for any two adjacent non-zero entries that are equal. If found, two values share the same count — return `false`. Otherwise return `true`.

Sorting the frequency array is a simple way to detect duplicates without an extra hash set.

## Complexity Analysis

- **Time Complexity:** $O(n + V \log V)$ — $O(n)$ to count frequencies, $O(V \log V)$ to sort the fixed-size frequency array where $V = 2001$.
- **Space Complexity:** $O(V)$ — the fixed-size frequency array.
