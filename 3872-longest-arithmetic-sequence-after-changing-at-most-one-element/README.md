# 3872. Longest Arithmetic Sequence After Changing At Most One Element
| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Enumeration |
| Date | 2026-12-17 |
| LeetCode Link | https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/ |

## Intuition & Approach
1. **Arithmetic subarray without modifications** –  
   For every index we can pre‑compute the longest arithmetic subarray that ends at this index (`forward`) and the longest that starts at this index (`backward`). They are built in O(n) by checking whether the current difference matches the previous one.

2. **Why naïve enumeration fails** –  
   Trying every possible replacement value leads to O(n²) or worse because the replacement can be any integer. We must avoid enumerating values.

3. **Effect of a single change** –  
   Changing element `i` can only influence the arithmetic progression that touches its left neighbour `i‑1` and/or right neighbour `i+1`. Consequently the optimal subarray after the change is one of three forms:  
   * extend the left arithmetic block by one element,  
   * extend the right block by one element,  
   * merge the left and right blocks through the changed element.

4. **Merging condition** –  
   *If both sides already have a defined common difference* (i.e. each side length ≥ 2) they must share the same difference **and** the middle element must be an integer that keeps that difference.  
   The required middle value is `x = (nums[i‑1] + nums[i+1]) / 2`. It is valid iff the sum is even.  

   *If at least one side has length 1* the missing difference can be chosen arbitrarily, therefore merging is always possible.

5. **Algorithm**  
   * Compute `forward[i]` – length of longest arithmetic suffix ending at `i`.  
   * Compute `backward[i]` – length of longest arithmetic prefix starting at `i`.  
   * Initialise answer with the best length without any change (`max(forward)`).  
   * Iterate each position `i` as the candidate to change and evaluate the three possibilities described above, updating the answer accordingly.  
   * Clamp the answer to `n` (the whole array).

6. **Data structures** – two integer vectors of size `n`. No extra heavy structures are needed, guaranteeing O(n) time and O(n) auxiliary space.

## Complexity Analysis
- **Time Complexity:** `O(n)` – one forward scan, one backward scan, and one linear iteration for the possible replacement.
- **Space Complexity:** `O(n)` – two auxiliary arrays (`forward`, `backward`). The algorithm uses only constant extra variables besides these arrays.