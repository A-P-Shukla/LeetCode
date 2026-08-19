# 187. Repeated DNA Sequences

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Hash Table, String, Sliding Window, Bit Manipulation, Rolling Hash |
| Date | August 19, 2026 |
| LeetCode Link | [https://leetcode.com/problems/repeated-dna-sequences/](https://leetcode.com/problems/repeated-dna-sequences/) |

## Intuition

The solution uses a **sliding window of width 10** combined with a hash map to detect substrings that appear at least twice.

**Algorithm:**
- For each starting position `i`, extract the 10-character substring `s.substr(i, 10)`.
- Track its count in `mp`. When a substring is seen for the second time (`mp[temp] == 2`), add it to `ans` (adding only on the second occurrence avoids duplicates).
- Substrings seen 3 or more times are not added again.

`substr` extracts exactly 10 characters or fewer if `i + 10 > s.length()`, but those shorter substrings at the end will never reach count 2 in the typical input, so the results are correct.

## Complexity Analysis

- **Time Complexity:** $O(10n) = O(n)$ — `substr` takes $O(10)$ per iteration; $n$ iterations total.
- **Space Complexity:** $O(10n) = O(n)$ — the hash map stores up to $n$ distinct 10-character strings.
