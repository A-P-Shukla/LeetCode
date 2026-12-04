# 3884. First Matching Character From Both Ends
| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Two Pointers, String |
| Date | 2026-12-04 |
| LeetCode Link | https://leetcode.com/problems/first-matching-character-from-both-ends/ |

## Intuition & Approach
The condition `s[i] == s[n‑i‑1]` directly compares characters that are symmetric with respect to the string’s ends.  
Scanning `i` from the leftmost position guarantees that the first index satisfying the equality is found.  
A naïve alternative would be to pre‑compute all pairs or use binary search, but those add unnecessary overhead; a single linear pass already yields the optimal answer because each pair is examined exactly once.

The algorithm:
1. Let `n = s.length()`.
2. For `i` from `0` to `n‑1` (or stop at `n/2`—both are safe):
   - Compare `s[i]` with `s[n‑i‑1]`.
   - If equal, return `i` immediately.
3. If the loop ends without a match, return `-1`.

The middle character of an odd‑length string always matches itself, so the loop will inevitably succeed at `i = n/2` unless a smaller index already satisfied the condition.

## Complexity Analysis
- **Time Complexity:** $O(n)$ – each index is examined once, and the comparison is $O(1)$.
- **Space Complexity:** $O(1)$ – only a few scalar variables are used; no auxiliary containers are allocated.