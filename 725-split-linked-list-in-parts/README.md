# 725. Split Linked List in Parts

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Linked List, Array |
| Date | July 14, 2026 |
| LeetCode Link | [https://leetcode.com/problems/split-linked-list-in-parts/](https://leetcode.com/problems/split-linked-list-in-parts/) |

## Intuition

Each part should be as equal in size as possible, with earlier parts getting one extra node when the list doesn't divide evenly. The solution computes `baseSize = size / k` and `extra = size % k` upfront, then fills each of the `k` output slots.

**How it works:**
1. Count total `size` with a preliminary pass.
2. For each part `i`:
   - `partSize = baseSize + (i < extra ? 1 : 0)` — the first `extra` parts get one more node.
   - Walk `curr` forward `partSize - 1` steps (we start at the head of this part).
   - Cut the list: save `curr->next` as `nextPart`, then `curr->next = nullptr`.
   - Advance `curr = nextPart` for the next iteration.
3. If `curr` is `null` before all parts are assigned, remaining slots get `nullptr`.

## Complexity Analysis

- **Time Complexity:** $O(n + k)$ — one counting pass plus one splitting pass totaling $n$ node visits, plus up to $k$ null-slot assignments.
- **Space Complexity:** $O(k)$ — the output vector.
