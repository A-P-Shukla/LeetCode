# 3732. Maximum Product of Three Elements After One Replacement
| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Math, Greedy, Sorting |
| Date | 2026-12-12 |
| LeetCode Link | https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/ |

## Intuition & Approach
1. **Exact‑one replacement** – we may change any single element to any integer in \([-10^5,10^5]\).  
   The replacement value can be chosen **after** we decide which three indices will be used for the final product.

2. **Two ways to obtain the optimum**  
   *a)* **Ignore the replaced element** – replace some element that we never pick.  
   The product is then simply the maximum product of any three original numbers.  

   *b)* **Use the replaced element** – pick two original numbers `a` and `b` and replace the third index with a value `v`.  
   For a fixed pair `(a,b)` the product becomes `a * b * v`.  
   Because `v` can be any integer in \([-M, M]\) where `M = 10^5`, we can always choose its sign to make the product **non‑negative** and its magnitude maximal:  

   - If `a*b ≥ 0`, pick `v =  M` → product = `|a*b| * M`.  
   - If `a*b < 0`, pick `v = -M` → product = `|a*b| * M`.  

   Hence the best product that uses the replacement is  
   \[
   \max_{i<j} |\,\text{nums}[i]\times\text{nums}[j]\,| \times M.
   \]

3. **What must be computed**  
   * `orig_max` – the maximum product of any three distinct original elements. Classic “max‑product‑of‑three” problem: after sorting, the answer is the larger of  
     - product of the three largest numbers, and  
     - product of the two smallest (most negative) numbers with the largest number.  

   * `pair_max_abs` – the maximum absolute product of any two distinct original elements. After sorting the array we only need to examine a constant set of candidates:
     - two largest values,
     - two smallest values,
     - smallest * largest (covers the case of one negative and one positive with the largest magnitude).

4. **Final answer**  
   \[
   \text{answer} = \max\bigl(\text{orig\_max},\; \text{pair\_max\_abs}\times M\bigr)
   \]

   This covers both possibilities (using or discarding the replaced element). The algorithm works for any `n ≥ 3`, including the edge case `n = 3` where the replaced element must be part of the three‑way product.

## Complexity Analysis
- Sorting the array: `O(n log n)` time, `O(1)` extra space (in‑place).  
- All subsequent calculations are constant time.  

Overall:  
- **Time Complexity:** `O(n log n)`  
- **Space Complexity:** `O(1)` auxiliary (ignoring the input storage).