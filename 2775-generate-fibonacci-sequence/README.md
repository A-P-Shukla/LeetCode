# 2775. Generate Fibonacci Sequence

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Generator |
| Date | September 15, 2026 |
| LeetCode Link | [https://leetcode.com/problems/generate-fibonacci-sequence/](https://leetcode.com/problems/generate-fibonacci-sequence/) |

## Intuition

JavaScript generator functions can produce an infinite sequence lazily — each call to `.next()` resumes execution and yields the next value without computing the whole sequence upfront. The Fibonacci sequence is a natural fit: maintain the two most recent values and yield one per call.

**Approach:**
- Declare `fibGenerator` as a generator function (`function*`).
- Initialize `a = 0` and `b = 1`.
- Inside an infinite `while(true)` loop, `yield a` to emit the current Fibonacci number.
- Then update: save `a` as `temp`, set `a = b`, set `b = b + temp`. This advances the pair one step forward.

Each `.next()` call resumes after the last `yield`, produces the next Fibonacci number, and suspends again — no recursion or array allocation required.

## Complexity Analysis

- **Time Complexity:** $O(1)$ per `.next()` call — each call does a constant amount of work.
- **Space Complexity:** $O(1)$ — only two variables (`a` and `b`) are stored regardless of how many values are generated.
