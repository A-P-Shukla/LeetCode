# 2104. Sum of Subarray Ranges

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Stack, Monotonic Stack |
| Date | 2026-12-20 |
| LeetCode Link | https://leetcode.com/problems/sum-of-subarray-ranges/ |

## Intuition & Approach
The range of a subarray equals **max(subarray) – min(subarray)**.  
Summing this over all subarrays can be split into two independent sums:

* **Smax** = Σ max(subarray)  
* **Smin** = Σ min(subarray)  

Answer = Smax – Smin.

Thus the problem reduces to: *for each element `nums[i]`, count how many subarrays treat it as the maximum (or minimum) and multiply by its value*.  

A naïve O(n²) scan for each element would explode.  
The monotonic‑stack technique yields the exact count in **O(n)**:

1. **Maximum contribution**  
   - Find the index of the **previous greater element** (`prevGreater`) (strictly >).  
   - Find the index of the **next greater‑or‑equal element** (`nextGreaterOrEqual`).  
   - For any subarray where `nums[i]` is the **leftmost** maximum, its left boundary can be anywhere in `(prevGreater, i]` and right boundary anywhere in `[i, nextGreaterOrEqual)`.  
   - Count = `(i - prevGreater) * (nextGreaterOrEqual - i)`.

2. **Minimum contribution** (symmetrical)  
   - Use **previous less element** (`prevLess`) (strictly <).  
   - Use **next less‑or‑equal element** (`nextLessOrEqual`).  
   - Count = `(i - prevLess) * (nextLessOrEqual - i)`.

The asymmetry (strict vs. non‑strict) guarantees each subarray is assigned to exactly one occurrence when duplicates exist, preventing double‑counting.

Finally, accumulate `value * count` for max and min separately, then return `Smax - Smin`.

## Complexity Analysis
*Time*: Each pass (max and min) traverses the array once while pushing/popping each index at most once → **O(n)**.  
*Space*: Two auxiliary stacks of indices, each holding at most `n` elements → **O(n)** auxiliary space (input array excluded).