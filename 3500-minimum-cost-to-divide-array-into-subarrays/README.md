# 3500. Minimum Cost to Divide Array Into Subarrays
| Property | Value |
| --- | --- |
| Difficulty | Hard |
| Topics | Array, Dynamic Programming, Prefix Sum, Li Chao Tree |
| Date | 2026-12-18 |
| LeetCode Link | https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/ |

## Intuition & Approach
1. **Prefix formulation** –  
   For a subarray that ends at position `r` (0‑indexed) and is the `i`‑th block, the cost is  

   \[
   \bigl(\text{prefSumNums}[r] + k\cdot i\bigr)\times\bigl(\text{prefSumCost}[r]-\text{prefSumCost}[l-1]\bigr)
   \]

   Only the prefix of `nums` up to `r` participates; the left boundary `l` only influences the
   summed `cost`.  
   Let  

   * `S[r] = Σ_{0..r} nums`  
   * `C[r] = Σ_{0..r} cost`  

   Then the cost of the last block that ends at `r` and starts after `j‑1` becomes  

   \[
   (S[r] + k\cdot i)\,C[r] - (S[r] + k\cdot i)\,C[j-1].
   \]

2. **Dynamic programming over number of blocks** –  
   Define  

   \[
   dp[r][i] = \text{minimum total cost to partition the prefix }[0..r]\text{ into exactly }i\text{ blocks}.
   \]

   Transition (last block starts at `j`):

   \[
   dp[r][i] = \min_{0\le j\le r}
     \bigl dp[j-1][i-1] + (S[r] + k\cdot i)\,(C[r]-C[j-1])\bigr).
   \]

   Base: `dp[-1][0] = 0`; all other impossible states are `+∞`.

3. **Extract a linear form** –  
   Rewrite the transition:

   \[
   dp[r][i] = (S[r] + k\!i)\,C[r] + \min_{j}
     \bigl dp[j-1][i-1] - (S[r] + k\!i)\,C[j-1]\bigr).
   \]

   For a fixed `i` the term `(S[r] + k·i)` is a known `x`.  
   The expression inside the minimum is a line in `x`:

   \[
   y = m\cdot x + b,\qquad
   m = -C[j-1],\; b = dp[j-1][i-1].
   \]

   Thus, **for each block count `i` we need a dynamic set of lines** (one per possible split point) and we must query the minimum at the current `x`.

4. **Monotone Convex Hull Trick** –  
   * `C[j]` is non‑decreasing ⇒ slopes `m = -C[j]` are **non‑increasing** as we insert lines in order of `j`.  
   * `S[r]` is non‑decreasing ⇒ query points `x = S[r] + k·i` are also **non‑decreasing** for increasing `r`.  

   Therefore a classic deque‑based convex hull (add lines with decreasing slopes, query with increasing `x`) gives amortised **O(1)** per operation.

5. **Overall DP** –  
   * Initialise `dp` for `i = 1`: a single block covering `[0..r]` costs `(S[r] + k)·C[r]`.  
   * For `i = 2 … n`  
        * start a fresh hull containing the line representing `j = 0` (`m = 0, b = 0`).  
        * sweep `r` from left to right, query the hull for the best previous split, compute `dp[r][i]`.  
        * after processing `r`, insert the line built from `dp[r][i‑1]` (if that state is feasible).  

   The answer is `min_i dp[n‑1][i]`.

6. **Why not a naïve O(n³) DP?**  
   The triple loop iterates over `i`, `r`, and `j`. With `n ≤ 1000` this would be ≈10⁹ operations – far beyond the time limit.  
   By turning the inner minimisation into a convex‑hull query we reduce the inner loop to *amortised* constant time, yielding **O(n²)** overall, well within limits.

## Complexity Analysis
* **Time** – For each possible number of blocks `i (1…n)` we perform a single left‑to‑right sweep, each step consisting of one hull query and one hull insertion. Both are amortised `O(1)`. Hence total time is  

  \[
  O\!\bigl(\sum_{i=1}^{n} n\bigr)=O(n^{2})\; (\le 10^{6}\text{ operations for }n=1000).
  \]

* **Space** – Prefix arrays `S` and `C` store `n` `long long`s. Two DP rows (`prev`, `cur`) of length `n` are kept, plus the deque for the hull (≤ n lines).  

  \[
  O(n)\text{ auxiliary space}.
  \]