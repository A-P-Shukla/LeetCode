# 189. Rotate Array

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Math, Two Pointers |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/rotate-array/](https://leetcode.com/problems/rotate-array/) |

## Intuition

The accepted solution uses **cyclic replacement**: each element is moved directly to its final rotated position, following cycles until every element has been placed.

**How cyclic replacement works:**
- After a right rotation by `k` (with `k %= n`), element at index `i` moves to index `(i + k) % n`.
- Starting from index `start`, we carry the displaced element and place it at its destination, then carry that displaced element to its destination, and so on until we return to `start` (completing one cycle).
- We then start a new cycle from `start + 1`, but only if elements remain unplaced (tracked by `count`).

**Why this is correct:**
- Every element is visited exactly once: the total number of placements equals `n`, tracked by `count`.
- When `gcd(n, k) = 1`, a single cycle covers all `n` elements. When `gcd(n, k) > 1`, there are multiple independent cycles (one per value in `0..gcd(n,k)-1`), each of length `n / gcd(n,k)`.
- The outer loop over `start` handles these multiple cycles naturally; `count < n` stops after all elements are processed.

**Edge case:** `k %= n` collapses rotations by a full cycle to a no-op, avoiding an infinite loop.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — every element is placed exactly once, so there are exactly `n` displacement steps total.
- **Space Complexity:** $O(1)$ — the rotation is done in-place using only a few scalar variables (`current`, `prev`, `temp`, `count`).
