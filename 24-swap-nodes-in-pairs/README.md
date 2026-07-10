# 24. Swap Nodes in Pairs

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Linked List, Recursion |
| Date | July 10, 2026 |
| LeetCode Link | [https://leetcode.com/problems/swap-nodes-in-pairs/](https://leetcode.com/problems/swap-nodes-in-pairs/) |

## Intuition

The solution swaps each adjacent pair **recursively**. For a list `A -> B -> C -> D -> ...`:

1. Recursively swap the tail starting at `C`, obtaining the already-swapped sublist.
2. Set `B->next = A` and `A->next = <swapped tail>`.
3. Return `B` as the new head of this pair.

Base cases: an empty list or a single-node list is returned unchanged (no pair to swap).

The recursion processes pairs from right to left in the call stack, so each pair is correctly stitched to the already-processed remainder when it unwinds.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — every node is visited exactly once.
- **Space Complexity:** $O(n/2)$ — the call stack holds one frame per pair.
