# 1925. Count Nice Pairs in an Array

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Hash Table, Math, Counting |
| Date | July 28, 2026 |
| LeetCode Link | [https://leetcode.com/problems/count-nice-pairs-in-an-array/](https://leetcode.com/problems/count-nice-pairs-in-an-array/) |

## Intuition

A nice pair `(i, j)` satisfies `nums[i] + rev(nums[j]) == nums[j] + rev(nums[i])`, which rearranges to `nums[i] - rev(nums[i]) == nums[j] - rev(nums[j])`. So the problem reduces to counting pairs with equal values of `x - rev(x)`.

**Approach:**
- Transform each element in place: `nums[i] = nums[i] - rev(nums[i])`.
- Count how many pairs share the same transformed value using a hash map.
- Scan left to right: for each element, the number of new pairs it forms equals `mp[nums[i]]` (the count of prior elements with the same value). Add that to the result modulo $10^9 + 7$, then increment `mp[nums[i]]`.

The `rev` helper reverses the decimal digits of a number.

## Complexity Analysis

- **Time Complexity:** $O(n \cdot d)$ — where $d$ is the number of digits (at most 9), making it effectively $O(n)$.
- **Space Complexity:** $O(n)$ — the hash map holds at most $n$ distinct transformed values.
