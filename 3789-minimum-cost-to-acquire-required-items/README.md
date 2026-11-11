# 3789. Minimum Cost to Acquire Required Items

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Math, Greedy |
| Date | November 11, 2026 |
| LeetCode Link | [https://leetcode.com/problems/minimum-cost-to-acquire-required-items/](https://leetcode.com/problems/minimum-cost-to-acquire-required-items/) |

## Intuition

We need `need1` units of type 1 and `need2` units of type 2. Three item types are available: type 1 alone (`cost1`), type 2 alone (`cost2`), and a combined item that satisfies one unit of each (`costBoth`).

**Three-candidate enumeration:**
- **Option A:** Buy everything separately — `need1 * cost1 + need2 * cost2`.
- **Option B:** Cover all requirements using only combined items — `costBoth * max(need1, need2)`. This works because buying `max(need1, need2)` combined items covers both quotas, with surplus on the smaller one.
- **Option C:** Pair up as many combined items as possible, then cover the leftover with individual items. Let `mn = min(need1, need2)`. Buy `mn` combined items (covering both quotas up to the smaller requirement), then buy the excess of the larger quota individually: `costBoth * mn + (need1 - mn) * cost1 + (need2 - mn) * cost2`.

The answer is `min(A, B, C)`.

**Why all three candidates are needed:** Option B is only cheaper than C when `costBoth < min(cost1, cost2)` and the surplus from buying extra combined items costs less than buying individually. Option A is better when both individual costs are cheaper than any use of combined items. Option C captures the mixed strategy.

## Complexity Analysis

- **Time Complexity:** $O(1)$ — a fixed number of arithmetic operations regardless of input.
- **Space Complexity:** $O(1)$ — no auxiliary data structures.
