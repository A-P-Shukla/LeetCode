# 2903. Insert Greatest Common Divisors in Linked List

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Linked List, Math, Number Theory |
| Date | July 17, 2026 |
| LeetCode Link | [https://leetcode.com/problems/insert-greatest-common-divisors-in-linked-list/](https://leetcode.com/problems/insert-greatest-common-divisors-in-linked-list/) |

## Intuition

Between every pair of adjacent nodes we need to insert a new node whose value is the GCD of the two neighbors. A single forward traversal handles this: at each step we compute the GCD of the current node and its successor, splice in the new node, then jump past it to the original successor.

**Approach:**
- Use pointer `curr` starting at `head`.
- While `curr` and `curr->next` are both non-null:
  - Create a new node with value `gcd(curr->val, curr->next->val)` and `next` pointing to `curr->next`.
  - Set `curr->next = newNode`.
  - Advance `curr = newNode->next` to skip the inserted node and move to the original next.
- Return `head` unchanged.

## Complexity Analysis

- **Time Complexity:** $O(n \cdot \log(\min(a, b)))$ — one GCD computation per adjacent pair; each GCD takes $O(\log(\min(a, b)))$ with the Euclidean algorithm.
- **Space Complexity:** $O(n)$ — $n - 1$ new nodes are allocated for a list of length $n$.
