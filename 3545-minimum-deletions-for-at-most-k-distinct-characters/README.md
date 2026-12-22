# 3545. Minimum Deletions for At Most K Distinct Characters

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Hash Table, String, Greedy, Sorting, Counting |
| Date | 2026-12-22 |
| LeetCode Link | https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/ |

## Intuition & Approach
1. **Frequency counting** – The only property that matters for each character is how many times it appears.  
2. **Current distinct count** – Let `d` be the number of characters whose frequency > 0.  
3. **When `d ≤ k`** – No deletions are required because the constraint is already satisfied.  
4. **When `d > k`** – We must eliminate entire characters until only `k` distinct ones remain.  
5. **Greedy choice** – To minimize the total deletions we should discard the characters with the *smallest* frequencies first. Deleting a low‑frequency character removes fewer total characters than deleting a high‑frequency one while achieving the same reduction in distinct count.  
6. **Implementation steps**  
   - Count frequencies of all 26 lowercase letters.  
   - Extract the non‑zero frequencies into a list `freqs`.  
   - If `freqs.size() ≤ k` return 0.  
   - Sort `freqs` ascending.  
   - Delete the first `freqs.size() - k` frequencies; the sum of these frequencies is the answer.

The greedy ordering is optimal because each deletion reduces the distinct count by exactly one, and the cost of each such reduction is independent of the others. Selecting the minimal cost for each reduction yields the global minimum.

## Complexity Analysis
- **Time Complexity:** `O(n + m log m)` where `n = s.length` for counting and `m ≤ 26` for sorting the frequency list. Practically `O(n)`.  
- **Space Complexity:** `O(m)` for the frequency array and the list of non‑zero counts; with `m ≤ 26` this is `O(1)` auxiliary space.