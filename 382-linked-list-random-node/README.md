# 382. Linked List Random Node

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Linked List, Math, Reservoir Sampling, Randomized |
| Date | July 10, 2026 |
| LeetCode Link | [https://leetcode.com/problems/linked-list-random-node/](https://leetcode.com/problems/linked-list-random-node/) |

## Intuition

The solution uses **Reservoir Sampling** (specifically, Knuth's Algorithm R for a reservoir of size 1). This yields a uniformly random node value using $O(1)$ extra space and without knowing the list length in advance.

**How it works:**
- Traverse the list while maintaining a counter `n` (count of nodes seen so far).
- For each node, pick a random integer `x` in `[1, n]`. If `x == n` (probability $1/n$), set `ans = node->val`.

After processing $n$ nodes, every node has been selected with equal probability $1/n$:
- The first node is selected at step 1 (probability 1) and replaced at each later step $k$ with probability $(k-1)/k$ not being replaced, leaving a final survival probability of $\prod_{k=2}^{n} (k-1)/k = 1/n$.
- The same argument applies symmetrically to every node.

## Complexity Analysis

- **Time Complexity:** $O(n)$ per `getRandom` call — full traversal each time.
- **Space Complexity:** $O(1)$ — only the head pointer is stored.
