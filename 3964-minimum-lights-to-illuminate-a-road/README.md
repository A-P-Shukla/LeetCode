# 3964. Minimum Lights to Illuminate a Road
| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Prefix Sum |
| Date | 2026-12-28 |
| LeetCode Link | https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/ |

## Intuition & Approach
1. **Existing illumination as intervals**  
   Each working bulb at index `i` with power `v = lights[i] (>0)` lights the contiguous segment  
   \[L = max(0, i‑v), R = min(n‑1, i+v)\].  
   The union of all such intervals defines the positions already visible.

2. **Transform to a coverage array**  
   Using a difference array we can apply range‑adds in O(1) per bulb and obtain a prefix sum that tells, for every position, whether it is illuminated (`count > 0`) or not.

3. **Identify gaps**  
   Scan the resulting Boolean visibility array. Consecutive `false` entries form a *gap* that must be covered by newly installed bulbs.

4. **Optimal placement of new bulbs**  
   A new bulb always covers at most three consecutive positions (radius 1).  
   For a gap of length `len`, the smallest number of bulbs required is  
   `ceil(len / 3) = (len + 2) / 3` (integer arithmetic).  
   This holds even at the borders because a bulb placed on the first or last index still covers two positions, which never forces an extra bulb beyond the ceiling formula.

5. **Aggregate answer**  
   Sum the ceiling values over all gaps.

The algorithm is linear, requires only a few auxiliary arrays, and avoids any greedy placement simulation—the ceiling formula already captures the optimal count.

## Complexity Analysis
- **Time Complexity:** `O(n)` – one pass to build the difference array, one prefix‑sum pass, and one final scan to accumulate gap contributions.
- **Space Complexity:** `O(n)` – the difference and visibility arrays (both size `n`). No recursion, so call‑stack depth is `O(1)`.