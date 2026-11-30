# 1357. Apply Discount Every n Orders
| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Hash Table, Design |
| Date | 2026-11-30 |
| LeetCode Link | https://leetcode.com/problems/apply-discount-every-n-orders/ |

## Intuition & Approach
The supermarket provides a fixed percentage discount to every *n*‑th customer.  
All that is required is to keep a running count of how many customers have been served and, for each bill, compute the subtotal using the known product‑price mapping.  

Key observations:
1. **Product lookup must be O(1).**  
   A hash table (`unordered_map` in C++, `dict` in Python) maps each product ID to its unit price. This eliminates repeated linear scans of the `products` array.
2. **Discount decision is purely positional.**  
   Increment a counter each time `getBill` is called. If the counter is divisible by `n`, apply the discount; otherwise, charge the full subtotal.
3. **Precision.**  
   The result is required as a floating‑point number with tolerance `1e-5`. Using `double` (C++) or `float` (Python) and performing the multiplication after the subtotal avoids integer overflow and preserves required precision.

Why not pre‑compute anything else?  
All inputs (`product`, `amount`) are unique per call, and the maximum number of calls (1000) is tiny. The overhead of building a more complex structure (e.g., segment tree) would be unnecessary and would increase both time and space without any benefit.

The algorithm therefore consists of:
- Build a hash map from `products[i]` → `prices[i]` during construction.  
- On each `getBill`:
  * Iterate over the `product` and `amount` arrays, summing `amount[j] * price[product[j]]`.
  * Increment the served‑customer counter.
  * If the counter modulo `n` equals zero, multiply the subtotal by `(100 - discount) / 100.0`.
  * Return the final amount as a `double`.

Both languages follow the identical logic.

## Complexity Analysis
- **Time Complexity:**  
  Construction: `O(p)` where `p = products.length` (≤ 200).  
  Each `getBill`: `O(k)` where `k = product.length` (≤ p). All other operations are O(1).  
  Hence overall per‑call time is linear in the size of the current bill.
- **Space Complexity:**  
  The hash map stores `p` entries → `O(p)` auxiliary space.  
  No recursion or additional data structures are used, so the call‑stack depth is `O(1)`.