# 1354. Find Players With Zero or One Losses

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Hash Table, Sorting |
| Date | July 20, 2026 |
| LeetCode Link | [https://leetcode.com/problems/find-players-with-zero-or-one-losses/](https://leetcode.com/problems/find-players-with-zero-or-one-losses/) |

## Intuition

We need to find players who never lost and players who lost exactly once. A hash map keyed by player tracks their loss count.

**Approach:**
- Scan all matches. For each match, increment the loser's count in `lost_map`.
- Then scan again: for each winner, if they have no entry in `lost_map`, they never lost — add them to `notLost` and mark their entry as 2 (a sentinel so duplicates are skipped). For each loser, if their count is exactly 1, add them to `lostOnce`.
- Sort both result lists before returning.

The sentinel value of 2 for winners prevents the same winner from being added multiple times across matches, while the existing loser count naturally handles the `lostOnce` filter.

## Complexity Analysis

- **Time Complexity:** $O(n \log n)$ — two linear scans over `n` matches plus sorting the result lists.
- **Space Complexity:** $O(n)$ — the hash map and result vectors hold at most $O(n)$ entries.
