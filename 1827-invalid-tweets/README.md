# 1683. Invalid Tweets

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Database |
| Date | July 9, 2026 |
| LeetCode Link | [https://leetcode.com/problems/invalid-tweets/](https://leetcode.com/problems/invalid-tweets/) |

## Intuition

A tweet is invalid when its content contains more than 15 characters. Filter the Tweets table with LENGTH(content) > 15 and return matching tweet_id values.

## Complexity Analysis

- **Time Complexity:** Database-engine dependent; the query evaluates content length for candidate rows.
- **Space Complexity:** Database-engine dependent; no application-level data structure is used.
