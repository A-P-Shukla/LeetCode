# 1201. Ugly Number III
| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Math, Binary Search, Number Theory, Least Common Multiple, Euclidean Algorithm, Inclusion-Exclusion Principle |
| Date | 2026-12-01 |
| LeetCode Link | https://leetcode.com/problems/ugly-number-iii/ |

## Intuition & Approach
An *ugly number* in this problem is any positive integer divisible by at least one of `a`, `b` or `c`.  
The task is to find the `n`‑th such number when `n` can be as large as `10^9`. Enumerating numbers up to the answer is impossible.

The monotonic property is key: if we fix a value `x`, we can *count* how many ugly numbers are ≤ `x`. This count is non‑decreasing with `x`. Therefore we can binary‑search the smallest `x` whose count is ≥ `n`. The answer will be that `x`.

**Counting with Inclusion‑Exclusion**  
Let `cnt(x)` be the number of integers ≤ `x` divisible by `a` or `b` or `c`.  
Using inclusion‑exclusion:

```
cnt = x/a + x/b + x/c
      - x/lcm(a,b) - x/lcm(a,c) - x/lcm(b,c)
      + x/lcm(a,b,c)
```

All divisions are integer divisions. Computing `lcm` safely requires the greatest common divisor (GCD):
`lcm(p,q) = p / gcd(p,q) * q`.  
Because the product of the three inputs can reach `10^18`, all intermediate calculations must use 64‑bit (`long long` / Python `int`) to avoid overflow.

**Binary Search Bounds**  
The problem guarantees the answer ≤ `2·10^9`. We can set `low = 1`, `high = 2·10^9`. In each iteration we compute `mid = (low + high) / 2`. If `cnt(mid) >= n`, the answer lies at `mid` or left; otherwise it lies right. The loop terminates when `low == high`, yielding the minimal `x` with sufficient count – exactly the `n`‑th ugly number.

**Why Sub‑optimal Methods Fail**  
- *Heap / DP* generating numbers in order runs in O(n) time, impossible for `n = 10^9`.  
- *Linear scan* up to answer also O(answer) ≈ 2·10^9, far too slow.  
Binary search reduces the problem to O(log answer) ≈ 31 iterations, each O(1) counting, meeting constraints.

## Complexity Analysis
- **Time Complexity:** `O(log M)`, where `M = 2·10^9`. Each iteration performs a constant amount of arithmetic, so total ≈ 31 operations.
- **Space Complexity:** `O(1)` auxiliary space. Only a few 64‑bit variables are stored; recursion depth is zero.