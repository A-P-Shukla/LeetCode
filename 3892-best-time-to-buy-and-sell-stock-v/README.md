# 3892. Best Time to Buy and Sell Stock V

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Dynamic Programming |
| Date | July 25, 2026 |
| LeetCode Link | [https://leetcode.com/problems/best-time-to-buy-and-sell-stock-v/](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-v/) |

## Intuition

This is a generalization of the stock trading problem where we can make at most `k` transactions and each transaction can be either a standard long (buy low, sell high) or a short (sell high, buy low). Three states per transaction count model this:

- State 0: not holding any position.
- State 1: holding a long position (bought at some price, waiting to sell higher).
- State 2: holding a short position (sold at some price, waiting to buy lower).

**Approach:**
- Define `f[i][j][s]` as the maximum profit after day `i`, having completed or opened `j` transactions, in state `s`.
- Transitions for day `i`, transaction count `j`:
  - `f[i][j][0] = max(rest, close long, close short)` — stay flat, sell a long, or cover a short.
  - `f[i][j][1] = max(hold long, open new long)` — keep the long or open one (using a completed transaction slot).
  - `f[i][j][2] = max(hold short, open new short)` — keep the short or open one.
- Base case: on day 0, for any `j ≥ 1`, we can open a long (`-prices[0]`) or a short (`+prices[0]`).
- Answer is `f[n-1][k][0]` — after the last day, all positions closed, up to `k` transactions used.

## Complexity Analysis

- **Time Complexity:** $O(n \cdot k)$ — filling the 3D DP table of size $n \times (k+1) \times 3$.
- **Space Complexity:** $O(n \cdot k)$ — the full DP table is stored (can be optimized to $O(k)$ with rolling arrays).
