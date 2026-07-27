# 843. Binary Trees With Factors

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Hash Table, Dynamic Programming |
| Date | July 27, 2026 |
| LeetCode Link | [https://leetcode.com/problems/binary-trees-with-factors/](https://leetcode.com/problems/binary-trees-with-factors/) |

## Intuition

The solution uses **dynamic programming** on a sorted array. `mp[v]` stores the number of distinct binary trees rooted at value `v`.

**Recurrence:**
- Every value can be a leaf, contributing 1 tree.
- For each value `root = arr[i]`, consider all smaller values `lc = arr[j]`. If `root % lc == 0` and `root / lc` is also in the array, then `lc` can be the left child and `root / lc` the right child. The number of such trees is `mp[lc] * mp[root / lc]`.
- `mp[root] += mp[lc] * mp[root / lc]` accumulates all such combinations.

Sorting ensures that when we compute `mp[root]`, all divisors `arr[j] < root` already have their `mp` values computed. The result is the sum of all `mp` values, taken modulo $10^9 + 7$.

## Complexity Analysis

- **Time Complexity:** $O(n^2)$ — for each of the $n$ elements, the inner loop checks $O(n)$ potential left children.
- **Space Complexity:** $O(n)$ — the hash map.
