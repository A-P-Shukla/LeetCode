# 560. Subarray Sum Equals K

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Hash Table, Prefix Sum |
| Date | August 21, 2026 |
| LeetCode Link | [https://leetcode.com/problems/subarray-sum-equals-k/](https://leetcode.com/problems/subarray-sum-equals-k/) |

## Intuition

The solution uses the **prefix sum + hash map** pattern to count subarrays with sum `k` in a single pass.

**Key observation:** A subarray `nums[i..j]` has sum `k` if and only if `prefix[j] - prefix[i-1] = k`, i.e. `prefix[j] - k = prefix[i-1]`. So for each position `j`, the number of valid starting points is the number of previously seen prefix sums equal to `curr_sum - k`.

**How it works:**
- `mp[0] = 1` accounts for subarrays starting from index 0 (prefix sum of an empty prefix is 0).
- Walk through the array, accumulating `curr_sum`.
- Look up `curr_sum - k` in `mp` and add its count to `count`.
- Then increment `mp[curr_sum]`.

Incrementing after the lookup prevents a subarray from counting itself.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — single pass with $O(1)$ hash map operations.
- **Space Complexity:** $O(n)$ — the hash map stores up to $n$ distinct prefix sums.
