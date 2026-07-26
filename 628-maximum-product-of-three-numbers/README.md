# 628. Maximum Product of Three Numbers

## Metadata
Property | Value
--- | ---
Difficulty | Easy
Topics | Array, Math, Sorting
Date | 2026-07-26
LeetCode Link | [Maximum Product of Three Numbers](https://leetcode.com/problems/maximum-product-of-three-numbers/)

## Intuition

To maximize the product of three integers, we must account for negative numbers:
1. The maximum product of three numbers is either the product of the **three largest** values, or the product of the **two smallest** (most negative) values and the **largest** value — multiplying two negatives yields a positive.

The C++ solution sorts the array and directly reads these values:
- `nums[n-1] * nums[n-2] * nums[n-3]` — three largest.
- `nums[0] * nums[1] * nums[n-1]` — two smallest and one largest.

The Python solution achieves the same in a **single linear pass** by tracking the top-3 maximums (`max1`, `max2`, `max3`) and top-2 minimums (`min1`, `min2`) without sorting.

Both approaches compare the same two candidate products and return the larger.

## Complexity Analysis

- **C++ (sort-based):** Time $O(N \log N)$, Space $O(1)$ auxiliary.
- **Python (linear scan):** Time $O(N)$, Space $O(1)$ — only five scalar tracking variables.
