# 3738. Longest Non-Decreasing Subarray After Replacing At Most One Element

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Dynamic Programming |
| Date | 2026-12-16 |
| LeetCode Link | https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/ |

## Intuition & Approach
1. **Baseline without replacement** –  
   For any index `i` we can compute the length of the longest non‑decreasing subarray that ends at `i` (`left[i]`) and that starts at `i` (`right[i]`).  
   `left[i] = (i>0 && nums[i] >= nums[i-1]) ? left[i-1] + 1 : 1`  
   `right[i] = (i+1<n && nums[i] <= nums[i+1]) ? right[i+1] + 1 : 1`  
   The maximum of `left[i]` (or `right[i]`) is the answer when we perform **no** replacement.

2. **Effect of a single replacement** –  
   Replacing the element at position `i` with an arbitrary value `x` gives us three possibilities:
   * Extend the left segment only: choose `x ≥ nums[i‑1]`. Length `left[i‑1] + 1`.
   * Extend the right segment only: choose `x ≤ nums[i+1]`. Length `right[i+1] + 1`.
   * Bridge both sides simultaneously: feasible **iff** `nums[i‑1] ≤ nums[i+1]`. Then we can pick `x` in `[nums[i‑1], nums[i+1]]` and obtain `left[i‑1] + 1 + right[i+1]`.

   Edge positions (`i = 0` or `i = n‑1`) have only one side to extend.

3. **Why simpler approaches fail** –  
   * Treating the problem as “remove at most one element” is insufficient because a replacement can *increase* an element, not just delete it.  
   * Greedy expansion from the first decreasing pair may miss a later better bridge; the DP arrays capture every prefix/suffix length in O(1) lookup.

4. **Algorithm**  
   * Build `left[]` and `right[]` in two linear passes.  
   * Initialise answer with the best non‑decreasing segment without any change.  
   * For each index `i`, compute the three candidate lengths described above and update the answer.  
   * The final answer cannot exceed `n`.

   All operations are O(1) per index, yielding an overall O(n) time algorithm with O(n) extra space.

## Complexity Analysis
* **Time Complexity:** `O(n)` – two passes to fill `left` and `right`, plus a single pass to evaluate every possible replacement.
* **Space Complexity:** `O(n)` – two auxiliary integer arrays of size `n` (`left` and `right`). The algorithm uses only constant extra space beyond these.