# 1844. Replace All Digits with Characters
| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | String |
| Date | 2026-12-13 |
| LeetCode Link | https://leetcode.com/problems/replace-all-digits-with-characters/ |

## Intuition & Approach
The string alternates between letters (even indices) and digits (odd indices).  
For each digit at position `i` we must compute the character that lies `digit` steps after the preceding letter `s[i‑1]`.  
Since the alphabet is contiguous in ASCII, the shift is a simple arithmetic operation:

```
newChar = char( s[i‑1] + (s[i] - '0') )
```

Because the problem guarantees the result never exceeds `'z'`, no wrap‑around handling is required.

The optimal strategy is a single linear pass:
1. Iterate `i` over odd indices (`1, 3, …`).  
2. Convert the digit character to an integer offset.  
3. Compute the shifted character using the preceding letter.  
4. Overwrite `s[i]` with the computed character.  

All operations are O(1); the loop touches each character once, yielding O(n) time and O(1) extra space.

Sub‑optimal approaches (e.g., building a new string with repeated concatenations or using `pow`/`stoi` for each digit) introduce unnecessary overhead or extra memory allocations. Direct in‑place mutation avoids these costs.

## Complexity Analysis
- **Time Complexity:** $O(n)$, where *n* = `s.length()`. Each character is processed a constant number of times.
- **Space Complexity:** $O(1)$ auxiliary space. The transformation is performed in‑place; only a few scalar variables are used.