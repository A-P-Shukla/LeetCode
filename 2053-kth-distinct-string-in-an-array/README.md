# 2053. Kth Distinct String in an Array
| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array, Hash Table, String, Counting |
| Date | 2026-12-30 |
| LeetCode Link | https://leetcode.com/problems/kth-distinct-string-in-an-array/ |

## Intuition & Approach
The definition of a *distinct* string is “appears exactly once in the whole array”.  
A naïve approach would scan the array for each element and count its occurrences on‑the‑fly – O(n²) time, unacceptable even for n=1000.  
The optimal strategy leverages a hash table (unordered_map / Counter) to record the frequency of every string in a single pass.  
Once we know each string’s frequency, a second linear pass respects the original order and selects the k‑th element whose count equals 1.  
If fewer than k distinct strings exist, we return an empty string.

Key reasoning points:
1. **Single pass counting** – O(n) time, O(m) space where m is the number of unique strings (≤ n).
2. **Order preservation** – a second pass over the original array guarantees the “order of appearance” requirement without extra bookkeeping.
3. **Early exit** – as soon as the k‑th distinct string is found, we return, avoiding unnecessary traversal.

## Complexity Analysis
- **Time Complexity:** O(n), where n = arr.length. First pass builds the frequency map, second pass scans for distinct strings.
- **Space Complexity:** O(m), with m the count of unique strings (≤ n). The hash table stores one entry per distinct value; no additional auxiliary containers proportional to n are needed beyond the map.