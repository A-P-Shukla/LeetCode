# 2348. Number of Zero-Filled Subarrays

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Math |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/number-of-zero-filled-subarrays/](https://leetcode.com/problems/number-of-zero-filled-subarrays/) |

## Intuition

A run of $k$ consecutive zeros contributes exactly $1 + 2 + \dots + k = \frac{k(k+1)}{2}$ zero-filled subarrays (one of length 1, two of length ≤ 2, …, one of length $k$). But we don't need to compute this sum explicitly at the end of each run — we can accumulate it **incrementally**.

**Incremental run tracking:**
Maintain `run` — the length of the current zero streak. For each element:
- If it is zero: `run += 1`. Then add `run` to the answer.
- If it is non-zero: reset `run = 0`.

**Why adding `run` each step is correct:** When we extend a zero run to length `run`, the number of *new* zero-filled subarrays ending at the current position is exactly `run` — one for each possible starting position within the current streak (lengths 1 through `run`). Summing `run` at each zero is equivalent to computing $\frac{k(k+1)}{2}$ per run, but avoids needing to detect run boundaries.

**Why `long long`:** For an all-zero array of length $n$, the answer is $\frac{n(n+1)}{2}$. At $n = 10^5$ this is ~$5 \times 10^9$, which overflows a 32-bit integer.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — a single pass through the array.
- **Space Complexity:** $O(1)$ — only two variables: `run` and `ans`.
