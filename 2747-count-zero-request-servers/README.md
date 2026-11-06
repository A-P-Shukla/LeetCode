# 2747. Count Zero Request Servers

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Hash Table, Sliding Window, Sorting |
| Date | November 06, 2026 |
| LeetCode Link | [https://leetcode.com/problems/count-zero-request-servers/](https://leetcode.com/problems/count-zero-request-servers/) |

## Intuition

Each query asks: given a time window `[queries[i] - x, queries[i]]`, how many of the `n` servers received **zero** requests in that window?

**Offline sliding window:**
1. Sort `logs` by timestamp.
2. Pair each query with its original index and sort queries by value, so the right boundary of the window moves monotonically forward.
3. Maintain a hash map `serverRequestCount` tracking the number of log entries in the current window for each server.
4. For each query in sorted order:
   - Advance `rightPointer` to include all logs with timestamp ≤ `queryTime`.
   - Advance `leftPointer` to exclude all logs with timestamp < `queryTime - x`.
   - When a server's count drops to zero, erase it from the map.
5. The answer for this query is `n - serverRequestCount.size()` — total servers minus those with at least one request in the window.

Sorting the queries lets us process them with two monotone pointers instead of re-scanning logs for every query independently.

## Complexity Analysis

- **Time Complexity:** $O((L + Q) \log(L + Q))$ — sorting logs and queries dominates; the two-pointer scan is $O(L + Q)$.
- **Space Complexity:** $O(L + Q)$ — the hash map holds at most $L$ entries; the query-pair array holds $Q$.
