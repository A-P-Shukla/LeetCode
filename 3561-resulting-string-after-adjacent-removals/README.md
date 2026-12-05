# 3561. Resulting String After Adjacent Removals
| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | String, Stack, Simulation |
| Date | 2026-12-05 |
| LeetCode Link | https://leetcode.com/problems/resulting-string-after-adjacent-removals/ |

## Intuition & Approach
The operation always removes the **leftmost** adjacent pair whose letters are consecutive in the circular alphabet (… x‑y, y‑z, z‑a …).  
Scanning the string from left to right while maintaining the already‑processed prefix gives us exactly this leftmost removal order:

* Keep a stack (or dynamic string) representing the current prefix after all possible deletions.
* When a new character `c` arrives, compare it with the top of the stack:
  * If they are consecutive (difference 1 or the wrap‑around pair `a`‑`z`), the leftmost removable pair is formed by the stack’s top and `c`. Pop the top – both characters vanish – and do **not** push `c`.
  * Otherwise, push `c` onto the stack; no removal is possible with earlier characters because any earlier removable pair would have been eliminated when its right character was processed.

Because each character is pushed at most once and popped at most once, the procedure faithfully reproduces the greedy left‑to‑right removal required by the problem, while running in linear time.

### Why naïve approaches fail
* Re‑scanning the whole string after each removal leads to *O(n²)* worst‑case behaviour (e.g., “abab…”) and exceeds the limit `10⁵`.
* Using two‑pointer window without a stack cannot correctly handle cascaded deletions where a removal creates a new adjacent pair spanning the deletion gap.

The stack‑based simulation resolves both issues by guaranteeing *O(1)* amortized work per character.

## Complexity Analysis
* **Time Complexity:** `O(n)` – each character is examined once; push/pop are `O(1)`.
* **Space Complexity:** `O(n)` – the stack stores at most the remaining characters.