# 2. Add Two Numbers

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Linked List, Math, Recursion |
| Date | July 13, 2026 |
| LeetCode Link | [https://leetcode.com/problems/add-two-numbers/](https://leetcode.com/problems/add-two-numbers/) |

## Intuition

The digits are stored in **reverse order**, so the head of each list corresponds to the least significant digit. The solution simulates standard grade-school addition, digit by digit, while handling carry propagation.

**How it works:**
- Traverse both lists simultaneously, summing corresponding digits plus the carry from the previous step.
- Each digit result (`sum % 10`) is stored in a new node prepended to `ans`; carry is `sum / 10`.
- After the loop, `ans` holds the result in reverse (the prepend trick builds it most-significant-digit first), so a final reversal produces the correct linked list.

**Key detail:** `sum` is initialized to `carry` at the start of each iteration (not 0), which correctly threads the carry through without an explicit variable reset.

## Complexity Analysis

- **Time Complexity:** $O(\max(m, n))$ — the loop runs for the length of the longer list.
- **Space Complexity:** $O(\max(m, n))$ — the result list has at most $\max(m, n) + 1$ nodes.
