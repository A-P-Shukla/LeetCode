# 23. Merge K Sorted Lists

| Property | Value |
| --- | --- |
| Difficulty | Hard |
| Topics | Linked List, Divide and Conquer, Heap (Priority Queue), Merge Sort |
| Date | July 10, 2026 |
| LeetCode Link | [https://leetcode.com/problems/merge-k-sorted-lists/](https://leetcode.com/problems/merge-k-sorted-lists/) |

## Intuition

The solution uses **divide and conquer**: split the array of lists into two halves, recursively merge each half, then merge the two resulting sorted lists. This is the linked-list analogue of merge sort.

`partitionAndMerge(start, end, lists)` recursively divides the range until it reaches a single list (base case), then merges pairs up the call stack using `mergeTwoLists`.

`mergeTwoLists` is a standard recursive merge of two sorted lists: compare the heads, attach the smaller one, and recurse on the remainder.

**Why divide and conquer beats naive pairwise merging:** Naive sequential merging does $O(kN)$ work. Dividing into two halves and merging produces $O(N \log k)$ work, since there are $\log k$ levels and each level processes $N$ total nodes.

## Complexity Analysis

- **Time Complexity:** $O(N \log k)$ — where $N$ is the total number of nodes across all lists and $k$ is the number of lists.
- **Space Complexity:** $O(\log k)$ — recursion depth of the divide step.
