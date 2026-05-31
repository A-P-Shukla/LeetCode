# 397. Integer Replacement

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Dynamic Programming, Greedy, Bit Manipulation, Memoization |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/integer-replacement/](https://leetcode.com/problems/integer-replacement/) |

## Intuition

For even `n`, dividing by 2 is always strictly optimal — it halves the number in one step, which no sequence of +1/-1 operations can match. The only non-trivial decision is when `n` is odd.

**Greedy bit analysis for odd `n`:**
When `n` is odd, both `n-1` and `n+1` are even, so the next step will be a division by 2. The question is which of `(n-1)/2` or `(n+1)/2` is smaller — or equivalently, which leads to a number more divisible by 2 (has more trailing zeros in binary).

- If the **second-lowest bit** of `n` is `0` (i.e., `(n >> 1) & 1 == 0`): `n` ends in `01` in binary. Decrementing gives `...00`, which is divisible by 4 — two halvings in a row. Prefer `n-1`.
- If the **second-lowest bit** of `n` is `1` (i.e., `(n >> 1) & 1 == 1`): `n` ends in `11` in binary. Incrementing gives `...00`, which is divisible by 4. Prefer `n+1`.

**Exception — `n == 3`:** The general rule would suggest incrementing (`3 → 4 → 2 → 1`, 3 steps), but decrementing is better (`3 → 2 → 1`, 2 steps). This is the only case where the greedy bit rule fails and must be special-cased.

**Why `long long`:** When `n` is at or near `INT_MAX` and we increment, `n+1` overflows a 32-bit integer. Using `long long` throughout avoids this.

## Complexity Analysis

- **Time Complexity:** $O(\log n)$ — the value at least halves every two steps (even step: divide by 2; odd step: ±1 then divide by 2).
- **Space Complexity:** $O(1)$ — iterative with no recursion stack or memoization table.
