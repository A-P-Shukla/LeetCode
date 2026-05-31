# 2044. Count Number of Maximum Bitwise-OR Subsets

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Backtracking, Bit Manipulation, Enumeration |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/count-number-of-maximum-bitwise-or-subsets/](https://leetcode.com/problems/count-number-of-maximum-bitwise-or-subsets/) |

## Intuition

The maximum achievable OR of any subset is the OR of **all** elements — because OR only sets bits, never clears them. Adding more elements can only raise (or maintain) the OR, never lower it. So the full array always achieves the ceiling.

**Bitmask enumeration:**
With `n ≤ 16`, the total number of non-empty subsets is $2^{16} = 65536$ — small enough to enumerate exhaustively. Each integer `mask` from `1` to `2^n - 1` represents a subset: bit `i` of `mask` indicates whether `nums[i]` is included.

**Algorithm:**
1. Compute `maxOr = OR of all elements`.
2. For each `mask` in `[1, 2^n)`:
   - Compute the OR of the corresponding subset.
   - If it equals `maxOr`, increment the count.

**Why we skip mask = 0:** The problem asks for non-empty subsets. The empty subset has OR = 0, which can only equal `maxOr` if all elements are 0 — but the constraint `1 ≤ nums[i]` rules this out.

**Alternative — Backtracking:** A DFS that passes the running OR as a parameter avoids recomputing subset ORs from scratch and is also $O(2^n)$ but with better cache behaviour on large inputs.

## Complexity Analysis

- **Time Complexity:** $O(2^n \cdot n)$ — $2^n$ subsets, each evaluated by iterating over $n$ bits.
- **Space Complexity:** $O(1)$ — no auxiliary storage beyond loop variables.
