# 3983. Subsequence After One Replacement
| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Two Pointers, String |
| Date | 2026-12-11 |
| LeetCode Link | https://leetcode.com/problems/subsequence-after-one-replacement/ |

## Intuition & Approach
The problem asks whether we can turn **s** into a subsequence of **t** after changing **at most one character** in **s**.  
If **s** is already a subsequence of **t**, the answer is trivially *true*.  
Otherwise we are allowed to “fix” exactly one position `k` in **s**: after the replacement the character at `k` can be anything, therefore it can match any character of **t** that lies between the part of **s** matched before `k` and the part matched after `k`.

Hence we need to know:

1. For every prefix `s[0..i]` the earliest index in **t** where this prefix can be matched.  
2. For every suffix `s[i..n‑1]` the latest index in **t** where this suffix can be matched.

If we have a split position `k`, the prefix `s[0..k‑1]` must finish **before** the suffix `s[k+1..]` starts, i.e.

```
earliest_position_of_prefix(k‑1) < latest_position_of_suffix(k+1)
```

If this inequality holds for any `k` (including the edge cases `k = 0` or `k = n‑1`), we can replace `s[k]` with the character that appears at any index between those two positions, and the whole string becomes a subsequence of **t**.

The two‑pointer technique yields both the earliest‑prefix positions and the latest‑suffix positions in linear time.

### Why naïve attempts fail
* Trying every possible replacement character leads to `O(26·n·m)` which is far too slow for `n, m ≤ 10⁵`.  
* Simulating the subsequence check after each possible replacement also requires `O(n·m)` in the worst case.  
* The prefix‑suffix split reduces the problem to a single linear scan, eliminating the exponential blow‑up.

## Complexity Analysis
*Time*: `O(|s| + |t|)` – one forward scan to build prefix positions, one backward scan for suffix positions, and a final linear pass to test all split points.  
*Space*: `O(|s|)` – two integer arrays of length `|s|` for prefix and suffix indices; the algorithm otherwise uses `O(1)` extra space.