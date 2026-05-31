# 2149. Rearrange Array Elements by Sign

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Two Pointers, Simulation |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/rearrange-array-elements-by-sign/](https://leetcode.com/problems/rearrange-array-elements-by-sign/) |

## Intuition

The problem guarantees equal counts of positives and negatives and requires the result to start with a positive. This means the final array always looks like `[+, -, +, -, ...]` — positives at even indices, negatives at odd indices.

**Two write-pointer approach (C++):**
Maintain two pointers into the output array:
- `pos = 0`, stepping by 2 — next slot for a positive number.
- `neg = 1`, stepping by 2 — next slot for a negative number.

Scan through the input once. For each element, write it to the appropriate pointer and advance that pointer by 2. Since counts are equal by guarantee, both pointers reach the end simultaneously.

**Why this is $O(1)$ extra space (excluding output):** We write directly to the result array without any intermediate lists. The two pointers replace the need for separate positive/negative queues.

**Python alternative — separate then interleave:** Split into `pos = [x for x in nums if x > 0]` and `neg = [x for x in nums if x < 0]`, then interleave with `zip`. This is $O(n)$ space for the two lists but is idiomatic and readable. Both approaches are $O(n)$ time.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — a single pass over the input.
- **Space Complexity:** $O(n)$ for the output array; $O(1)$ auxiliary space in the C++ approach.
