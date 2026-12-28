# 2288. Count Operations to Obtain Zero

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Math, Simulation |
| Date | September 16, 2026 |
| LeetCode Link | [https://leetcode.com/problems/count-operations-to-obtain-zero/](https://leetcode.com/problems/count-operations-to-obtain-zero/) |

## Intuition

Each operation subtracts the smaller number from the larger one. This is exactly the subtraction-based Euclidean algorithm for computing GCD. We simulate it directly until one of the numbers reaches zero.

**Approach:**
- While both `nums1` and `nums2` are non-zero, subtract the smaller from the larger and increment the count.
- The loop terminates when either value becomes 0.

The number of steps mirrors the GCD subtraction process, which terminates because at least one value strictly decreases every step.

## Complexity Analysis

- **Time Complexity:** $O(\max(nums1, nums2))$ in the worst case (e.g., one value is 1), but on average closer to $O(\log(\min(nums1, nums2)))$ similar to the Euclidean algorithm.
- **Space Complexity:** $O(1)$ — only two variables and a counter.
