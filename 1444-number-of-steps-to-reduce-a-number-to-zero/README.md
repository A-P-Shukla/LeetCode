# 1444. Number of Steps to Reduce a Number to Zero

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Math, Bit Manipulation |
| Date | September 16, 2026 |
| LeetCode Link | [https://leetcode.com/problems/number-of-steps-to-reduce-a-number-to-zero/](https://leetcode.com/problems/number-of-steps-to-reduce-a-number-to-zero/) |

## Intuition

The rules are simple: if `num` is even, divide it by 2; if it is odd, subtract 1. We simulate these steps directly until `num` reaches 0 and count how many operations were needed.

**Approach:**
- Use a `while` loop that runs as long as `num != 0`.
- Inside the loop, check parity: even → divide by 2; odd → subtract 1. Increment the counter after each step.

Each even operation halves the number (reduces its bit-length by 1), and each odd operation clears the lowest set bit (turns it even for the next step). The total steps equal the bit-length plus the number of set bits minus 1.

## Complexity Analysis

- **Time Complexity:** $O(\log n)$ — the number of steps is $O(\log n)$ since the value at least halves every two operations.
- **Space Complexity:** $O(1)$ — only a counter and the input value are stored.
