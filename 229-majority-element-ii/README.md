# 229. Majority Element II

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Hash Table, Sorting, Counting |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/majority-element-ii/](https://leetcode.com/problems/majority-element-ii/) |

## Intuition

There can be **at most 2** elements appearing more than $\lfloor n/3 \rfloor$ times — since three such elements would already account for more than $n$ occurrences total. This bound drives the algorithm.

**Boyer-Moore Voting extended to two candidates:**
We maintain two candidate/counter pairs `(cand1, cnt1)` and `(cand2, cnt2)`. For each element:
- If it matches `cand1`, increment `cnt1`.
- Else if it matches `cand2`, increment `cnt2`.
- Else if either counter is 0, replace that candidate.
- Otherwise, decrement **both** counters — this models "cancelling" three distinct elements, analogous to the classic majority vote where we cancel two distinct elements.

**Why decrementing both is correct:** If the current element is neither candidate, we can conceptually discard it along with one occurrence of each current candidate. Three distinct elements cancel each other out, and any element appearing more than $n/3$ times cannot be fully cancelled.

**Verification pass required:** The voting phase identifies *at most 2 survivors*, but a survivor isn't guaranteed to actually exceed the threshold. A second pass counts occurrences of `cand1` and `cand2` and filters by `count > n/3`.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — two linear passes over the array.
- **Space Complexity:** $O(1)$ — only four variables: two candidates and two counters.
