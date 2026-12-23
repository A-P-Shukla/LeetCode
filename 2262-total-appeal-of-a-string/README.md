# 2262. Total Appeal of A String
| Property | Value |
| --- | --- |
| Difficulty | Hard |
| Topics | Hash Table, String, Dynamic Programming |
| Date | 2026-12-23 |
| LeetCode Link | https://leetcode.com/problems/total-appeal-of-a-string/ |

## Intuition & Approach
The appeal of a substring equals the count of distinct characters it contains.  
Summing this over **all** substrings can be re‑phrased: for each character occurrence, count how many substrings treat this occurrence as *the* unique contribution of that character.  

Consider a character `c` at position `i` (0‑based). Let  

- `prev` = index of the previous occurrence of `c` (‑1 if none).  
- `next` = index of the next occurrence of `c` (n if none, where n = |s|).

A substring that contains position `i` contributes **1** to the appeal of `c` **iff** it does not contain any other occurrence of `c`.  
Therefore the left boundary of such a substring can be any position in `(prev, i]` (i‑prev choices) and the right boundary can be any position in `[i, next)` (next‑i choices).  

Hence the number of substrings for which this occurrence is the **sole** `c` is  

```
contribution_i = (i - prev) * (next - i)
```

Summing `contribution_i` for all positions and all characters yields the total appeal.  

Algorithm steps:

1. Scan left‑to‑right, store `prev` for each character and fill an array `left[i] = i - prev`.  
2. Scan right‑to‑left, store `next` for each character and compute `right = next - i`.  
3. Accumulate `left[i] * right` into a 64‑bit accumulator.  

All operations are O(n) with O(1) auxiliary arrays of size 26.

Why other approaches fail:  
- Brute‑force enumeration of substrings is O(n²) and impossible for n = 1e5.  
- Maintaining a sliding window with a hash set still requires O(n²) updates because each window shift may change the distinct count arbitrarily.  
- A DP that stores distinct counts for every substring also costs O(n²) space/time.  

The contribution method exploits the linearity of distinct‑character counting across substrings and reduces the problem to simple arithmetic per character occurrence.

## Complexity Analysis
- **Time Complexity:** O(n), where n = s.length(), due to two linear scans.  
- **Space Complexity:** O(n) for the `prevDist` array (or we can compute on the fly, still O(n) overall). The auxiliary per‑character arrays are O(1).