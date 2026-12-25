# 672. Bulb Switcher II
| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Math, Bit Manipulation, Depth-First Search, Breadth-First Search |
| Date | 2026-12-25 |
| LeetCode Link | https://leetcode.com/problems/bulb-switcher-ii/ |

## Intuition & Approach
1. **Observing periodicity**  
   The four operations are linear over GF(2) (XOR). Their effects repeat with a period of 6 bulbs because the patterns of even/odd and “3k+1” are defined modulo 2 and 3. Consequently, the state of bulbs beyond the third is fully determined by the first three bulbs. Therefore, only the first `min(n, 3)` bulbs need to be considered.

2. **Enumerating reachable states**  
   There are only four buttons, hence at most `2^4 = 16` distinct button‑press combinations. However, the requirement to make *exactly* `presses` moves introduces parity constraints:  
   - Pressing a button twice cancels its effect (since XOR twice = identity).  
   - The set of buttons pressed an odd number of times forms the actual transformation.  
   - The number of buttons used odd times must have the same parity as `presses` and cannot exceed `presses`.  
   This reduces the search space dramatically.

3. **Why brute force over all `presses` (up to 1000) is infeasible**  
   Direct BFS/DFS exploring every sequence of presses would be exponential (`4^presses`). Leveraging the parity reduction transforms the problem into a constant‑time lookup.

4. **Deriving the closed form**  
   By enumerating all feasible odd‑press subsets for small `presses` (0‑3) and observing the resulting distinct configurations of the first three bulbs, we obtain:

   - `presses == 0` → exactly 1 state (all on).
   - `presses == 1` → up to 4 states (if `n >= 3`), fewer when `n` is smaller.
   - `presses == 2` → up to 7 states (if `n >= 3`), capped at 4 when `n == 2`.
   - `presses >= 3` → up to 8 states (if `n >= 3`), capped at 4 when `n == 2`, and at 2 when `n == 1`.

   These values are derived once and stored in constant‑time conditionals.

5. **Algorithm**  
   - Clamp `n` to `min(n, 3)`.  
   - Use a series of `if`/`else` statements matching the cases above to return the pre‑computed answer.  
   - The algorithm runs in O(1) time and O(1) space.

## Complexity Analysis
- **Time Complexity:** `O(1)` – a constant number of arithmetic and branch operations.  
- **Space Complexity:** `O(1)` – only a handful of integer variables.