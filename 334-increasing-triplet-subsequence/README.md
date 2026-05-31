# 334. Increasing Triplet Subsequence

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Greedy |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/increasing-triplet-subsequence/](https://leetcode.com/problems/increasing-triplet-subsequence/) |

## Intuition

We need to find indices $i < j < k$ with `nums[i] < nums[j] < nums[k]`. A DP approach is $O(n^2)$. The greedy observation yields $O(n)$.

**Greedy — two running minima:**
Maintain:
- `first` — the smallest value seen so far (the best candidate for position 1 of the triplet).
- `second` — the smallest value seen that is greater than some earlier `first` (the best candidate for position 2).

For each new element `num`:
1. If `num <= first`: update `first`. We found a better (smaller) starting point.
2. Else if `num <= second`: update `second`. We found a better middle element.
3. Else: `num > second > first` — a valid triplet exists. Return true.

**The subtle invariant — why updating `first` doesn't break `second`:** When `first` is updated to a smaller value *after* `second` was already set, `second` still carries a valid "memory" — it means there exists some earlier value less than `second` (the old `first`). So if we later find a `num > second`, that triplet is still valid (using the original `first`, not the updated one).

**Edge cases:** The algorithm correctly handles duplicates because we use strict `<` comparisons — equal values don't satisfy the strictly increasing condition.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — a single pass with $O(1)$ work per element.
- **Space Complexity:** $O(1)$ — only two variables.
