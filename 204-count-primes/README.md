# 204. Count Primes

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Math, Enumeration, Number Theory |
| Date | August 8, 2026 |
| LeetCode Link | [https://leetcode.com/problems/count-primes/](https://leetcode.com/problems/count-primes/) |

## Intuition

The **Sieve of Eratosthenes** marks all composite numbers up to `n` in $O(n \log \log n)$ time, leaving only primes unmarked.

**How it works:**
1. Initialize a boolean array `isPrime` of size `n` with all `true`; mark `0` and `1` as `false`.
2. For each `num` from 2 to $\sqrt{n}$: if `isPrime[num]` is still `true`, mark all its multiples starting from `num * num` as `false`. Starting at `num * num` (not `2 * num`) is correct because smaller multiples were already marked by earlier primes.
3. Count remaining `true` entries from index 2 to `n - 1`.

The loop bound `num * num < n` correctly stops once `num` exceeds $\sqrt{n}$, since any composite number ≤ $n$ must have a factor ≤ $\sqrt{n}$.

## Complexity Analysis

- **Time Complexity:** $O(n \log \log n)$ — the sieve's inner loop runs in total $n/2 + n/3 + n/5 + \ldots$ steps, which converges to $O(n \log \log n)$.
- **Space Complexity:** $O(n)$ — the boolean sieve array.
