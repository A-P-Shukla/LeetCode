# 1009. Complement of Base 10 Integer

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Bit Manipulation |
| Date | March 11, 2026 |
| LeetCode Link | [https://leetcode.com/problems/complement-of-base-10-integer/](https://leetcode.com/problems/complement-of-base-10-integer/) |

## Intuition

The complement of a binary number flips every bit: 0 → 1 and 1 → 0. The bitwise XOR with 1 flips a single bit, so XOR-ing an integer with an all-ones bitmask of the same bit-length flips all of its bits at once.

**Example:** $n = 5$ is `101` in binary. The required bitmask is `111` (decimal 7). $5 \oplus 7 = $ `101` XOR `111` = `010` = 2, which is indeed the complement of 5.

**Building the bitmask:**
The bitmask must have exactly as many 1-bits as `n` has bits. We build it iteratively:
- Start with `mask = 1`.
- While `mask < n`: `mask = (mask << 1) | 1` — shift left and set the lowest bit.
- After the loop, `mask` is a sequence of all 1s with the same bit-length as `n`.

**Why `mask < n` as the loop condition:** The loop stops as soon as `mask` reaches or exceeds `n`, at which point `mask` has at least as many bits as `n`. Since `mask` is always of the form $2^k - 1$ (all 1s), it has exactly the same number of bits as `n` when it first reaches or exceeds `n`.

**Edge case — `n = 0`:** The binary representation is `"0"` (one bit), and its complement is `"1"` (decimal 1). The loop condition `mask < n` is immediately false (`0 < 0` is false), so `mask = 1` is used — returning `0 XOR 1 = 1`. Correct.

**Alternative:** `mask = (1 << bit_length(n)) - 1` using a bit-length function, but the iterative approach avoids any undefined behaviour from shifting by the full word size.

## Complexity Analysis

- **Time Complexity:** $O(\log n)$ — the loop runs once per bit in `n`; since $n < 10^9$, at most 30 iterations.
- **Space Complexity:** $O(1)$ — only a single integer variable for the bitmask.
