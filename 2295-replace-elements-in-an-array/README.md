# 2295. Replace Elements in an Array
| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Hash Table, Simulation |
| Date | 2026-12-10 |
| LeetCode Link | https://leetcode.com/problems/replace-elements-in-an-array/ |

## Intuition & Approach
The array `nums` contains distinct values, which allows a one‑to‑one mapping between each value and its index.  
Each operation replaces an existing value `old` with a new value `new`. Because `old` is guaranteed to be present and `new` absent, we can perform the replacement in **O(1)** by:

1. Maintaining a hash table `pos` where `pos[value] = index in nums`.
2. For each operation `[old, new]`:
   * Retrieve `idx = pos[old]`.
   * Write `nums[idx] = new`.
   * Erase the entry for `old` and insert `pos[new] = idx`.

The order of elements never changes; only the actual values at fixed positions are updated. After processing all `m` operations, `nums` already represents the final array.

Why not simulate by scanning `nums` for each operation? That would be `O(n*m)` and exceeds limits (`10^5`). Using the hash table reduces each operation to constant time, yielding linear overall complexity.

## Complexity Analysis
- **Time Complexity:** `O(n + m)`  
  Building the initial map takes `O(n)`. Each of the `m` operations performs a constant‑time lookup and update.
- **Space Complexity:** `O(n)`  
  The hash table stores one entry per element of `nums`.