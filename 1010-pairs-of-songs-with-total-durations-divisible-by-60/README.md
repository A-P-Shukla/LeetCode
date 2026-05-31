# 1010. Pairs of Songs With Total Durations Divisible by 60

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Hash Table, Counting |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/pairs-of-songs-with-total-durations-divisible-by-60/](https://leetcode.com/problems/pairs-of-songs-with-total-durations-divisible-by-60/) |

## Intuition

This is the same structural problem as **Two Sum**, but with modular arithmetic replacing exact equality. For any two songs with durations $a$ and $b$, we need $(a + b) \equiv 0 \pmod{60}$, which means $b \equiv (60 - a\%60) \pmod{60}$.

**Frequency array approach:**
- Maintain `count[60]` — a frequency table of remainders seen so far.
- For each song with duration `t`:
  1. Compute `r = t % 60`.
  2. Its complement remainder is `(60 - r) % 60` — the `% 60` handles the edge case where `r == 0` (complement would be 60, which wraps to 0).
  3. Add `count[(60 - r) % 60]` to the answer — that many previously seen songs pair with the current one.
  4. Increment `count[r]`.

**Why this is safe (no double-counting):** We query the complement *before* inserting the current remainder, exactly like the single-pass Two Sum. Each valid pair `(i, j)` with `i < j` is counted exactly once — when we process index `j`.

**Why a fixed array instead of a hash map:** The remainder is always in `[0, 59]`, so a size-60 array is both faster and uses constant space.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — a single pass with $O(1)$ work per element.
- **Space Complexity:** $O(1)$ — the frequency array has a fixed size of 60, independent of input size.
