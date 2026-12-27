# 3894. Traffic Signal Color
| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Math, String, Simulation |
| Date | 2026-12-27 |
| LeetCode Link | https://leetcode.com/problems/traffic-signal-color/ |

## Intuition & Approach
The problem describes a deterministic mapping from the integer `timer` to a traffic‑signal color. Because the mapping is piecewise constant and the intervals are non‑overlapping, a single pass of conditional checks in order of specificity yields the answer:

1. `timer == 0` → "Green"  
2. `timer == 30` → "Orange"  
3. `30 < timer && timer <= 90` → "Red"  

Any value not captured by the above three cases is outside the defined domain and must return "Invalid".  
No iteration, recursion, or auxiliary data structures are required; the solution is O(1) time and O(1) space.

## Complexity Analysis
- **Time Complexity:** \(O(1)\) – only a constant number of comparisons are performed regardless of input magnitude.  
- **Space Complexity:** \(O(1)\) – only a few scalar variables are used; no dynamic allocation.