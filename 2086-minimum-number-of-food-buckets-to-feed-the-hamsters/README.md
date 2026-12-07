# 2086. Minimum Number of Food Buckets to Feed the Hamsters
| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | String, Greedy, Dynamic Programming |
| Date | 2026-12-07 |
| LeetCode Link | https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/ |

## Intuition & Approach
A hamster can be fed only from a **directly adjacent** empty cell where a bucket is placed.  
Consequently each bucket can feed at most two hamsters: one on its left and one on its right.  
If a hamster has no empty neighbor, the task is impossible.

The optimal strategy is to place buckets as far to the **right** as possible while still feeding the current unfed hamster.  
Why rightmost?  
* A bucket at index `i+1` feeds hamster `i` and, if present, also feeds hamster `i+2`.  
* Placing the bucket at `i-1` can only feed hamster `i`; it never helps a future hamster because any future hamster is to the right.  
Thus the rightmost feasible position maximises future coverage and never hurts optimality.

Greedy algorithm (left‑to‑right scan):
1. Iterate through the string.  
2. When a hamster at position `i` is encountered and is still unfed:  
   * If `i+1` is an empty cell, place a bucket there.  
     * Mark hamster `i` as fed.  
     * If `i+2` is a hamster, mark it fed as well (the same bucket feeds it).  
   * else if `i-1` is an empty cell, place a bucket there and mark hamster `i` fed.  
   * else there is no empty neighbor → return `-1`.  
3. Continue scanning; already fed hamsters are skipped.

A boolean array `fed` tracks which hamsters are already satisfied, preventing double counting.  
The algorithm runs in linear time and uses linear extra space for the `fed` array (alternatively, O(1) extra space can be achieved by mutating the input string, but clarity is preferred).

### Correctness Proof (Sketch)
We prove by induction on the leftmost unfed hamster.

*Base*: Before processing any hamster, the invariant “all hamsters left of the current index are fed” holds trivially.

*Inductive Step*: Assume the invariant holds for index `i`.  
If hamster `i` is already fed, the invariant trivially extends to `i+1`.  
Otherwise `i` is unfed and has at least one empty neighbor (otherwise solution impossible).  

- **Case 1**: `i+1` is empty. Placing a bucket at `i+1` feeds hamster `i`. If hamster `i+2` exists, this bucket also feeds it, which cannot be worse than any alternative because any feasible solution must place a bucket in `{i-1, i+1}` to feed `i`. Choosing `i+1` never increases the number of buckets compared to choosing `i-1` (the latter cannot feed `i+2`). Hence an optimal solution exists that also places a bucket at `i+1`. Our algorithm mirrors that optimal choice, preserving optimality.

- **Case 2**: `i+1` is not empty but `i-1` is empty. The only possible placement to feed `i` is at `i-1`. Any feasible solution must do the same, so our choice is forced and optimal.

Thus after handling hamster `i`, the invariant holds for the next index. By induction, all hamsters become fed with the minimal possible number of buckets. If at any step no empty neighbor exists, no feasible solution exists, and the algorithm correctly returns `-1`.

## Complexity Analysis
- **Time Complexity**: `O(n)`, where `n = hamsters.length`. Each character is inspected a constant number of times.
- **Space Complexity**: `O(n)` for the auxiliary `fed` boolean array (can be reduced to `O(1)` by modifying the input string, but `O(n)` stays within limits).