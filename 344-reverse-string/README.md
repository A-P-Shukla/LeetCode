# 344. Reverse String

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Two Pointers, String |
| Date | August 7, 2026 |
| LeetCode Link | [https://leetcode.com/problems/reverse-string/](https://leetcode.com/problems/reverse-string/) |

## Intuition

The solution uses the classic **two-pointer swap** to reverse the character array in place. `i` starts at the beginning and `j` at the end; at each step the two characters are swapped and the pointers move toward the center.

The loop condition `i <= j` handles both odd-length arrays (the middle element is swapped with itself, a no-op) and even-length arrays (pointers meet in the middle without crossing). No extra memory is needed.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — $\lfloor n/2 \rfloor$ swaps.
- **Space Complexity:** $O(1)$ — in-place reversal.
