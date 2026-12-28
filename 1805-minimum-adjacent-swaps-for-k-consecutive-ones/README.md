# 1805. Minimum Adjacent Swaps for K Consecutive Ones

| Property | Value |
| --- | --- |
| Difficulty | Hard |
| Topics | Array, Greedy, Sliding Window, Prefix Sum |
| Date | August 05, 2026 |
| LeetCode Link | [https://leetcode.com/problems/minimum-adjacent-swaps-for-k-consecutive-ones/](https://leetcode.com/problems/minimum-adjacent-swaps-for-k-consecutive-ones/) |

## Intuition

The minimum swaps to cluster `k` ones together equals the minimum cost to gather any `k` ones to their median position. We can reduce this to a sliding-window problem over the positions of all 1s.

**Approach:**
- Collect the indices of all 1s into `occur`, then build a prefix sum `prefix` over `occur`.
- For a window of `k` ones (indices `i` to `j = i + k - 1`), the optimal meeting point is their median at `mid = i + k/2`. The cost is the sum of distances from every element in the window to `occur[mid]`.
  - Left cost: `(mid - i) * occur[mid] - (prefix[mid] - prefix[i])`
  - Right cost: `(prefix[j+1] - prefix[mid+1]) - (j - mid) * occur[mid]`
- Subtract `saves = left*(left+1)/2 + right*(right+1)/2`, which accounts for the gap compression that naturally occurs when ones are already adjacent.
- Slide the window over all positions and return the minimum total cost.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — building `occur` and `prefix` is linear, and the sliding window over `occur` is linear in the number of 1s.
- **Space Complexity:** $O(n)$ — `occur` and `prefix` each hold at most `n` entries.
