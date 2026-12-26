# 3842. Toggle Light Bulbs

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Array, Bit Manipulation |
| Date | December 26, 2026 |
| LeetCode Link | [https://leetcode.com/problems/toggle-light-bulbs/](https://leetcode.com/problems/toggle-light-bulbs/) |


## Intuition

Each bulb starts off. Processing a bulb number flips its state: off → on, or on → off. This is exactly XOR — toggling the same bulb an even number of times leaves it off; an odd number of times leaves it on.

**Approach:**
- Allocate a boolean array `st` of size 101 (bulbs are numbered 1–100).
- For each value in `bulbs`, XOR `st[value]` with 1 to flip it.
- Collect all indices where `st[i] == 1` — those are the bulbs that ended up on — and return them in ascending order (naturally obtained by iterating 0→100).

## Complexity Analysis

- **Time Complexity:** $O(n + 100)$ = $O(n)$ — one pass over `bulbs` to flip states, one pass over the fixed-size array to collect results.
- **Space Complexity:** $O(1)$ — the `st` array is fixed size (101) regardless of input.
