# 242. Valid Anagram

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Hash Table, String, Sorting |
| Date | August 7, 2026 |
| LeetCode Link | [https://leetcode.com/problems/valid-anagram/](https://leetcode.com/problems/valid-anagram/) |

## Intuition

Two strings are anagrams if and only if they contain the same characters with the same frequencies. The simplest way to verify this is to **sort both strings** and check for equality.

After sorting, identical characters are adjacent. If the two sorted strings are equal, the original strings must have used exactly the same characters in exactly the same quantities.

This approach requires no extra data structures but runs in $O(n \log n)$. A hash map approach would be $O(n)$ time and $O(1)$ space (for a fixed alphabet).

## Complexity Analysis

- **Time Complexity:** $O(n \log n)$ — sorting dominates.
- **Space Complexity:** $O(1)$ — `std::sort` on a string is in-place (or $O(\log n)$ for the sort's internal stack).
