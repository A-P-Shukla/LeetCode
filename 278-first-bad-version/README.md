# 278. First Bad Version
| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Binary Search, Interactive |
| Date | 2027-01-01 |
| LeetCode Link | https://leetcode.com/problems/first-bad-version/ |

## Intuition & Approach
Every version after a bad one is also bad, therefore the predicate *isBadVersion(v)* is monotonic: **false … false true … true**.  
The task is to locate the leftmost `true`. A naïve linear scan would call the API O(n) times, which is far from optimal. Because of monotonicity we can apply binary search, repeatedly discarding half of the search space while preserving the invariant that the first bad version lies within `[left, right]`.

Key details:
1. **Mid‑point computation** – use `left + (right - left) / 2` (or integer division) to avoid overflow when `n` approaches 2³¹‑1.
2. **Search invariant** – maintain `left` as a candidate that could be bad and `right` as a candidate that is definitely bad. Loop until `left == right`; at that point both point to the first bad version.
3. **API minimization** – each iteration makes exactly one `isBadVersion` call, yielding a logarithmic number of calls, `O(log n)`.

Why sub‑optimal approaches fail:
* **Linear scan**: O(n) calls, exceeds time limits for large `n`.
* **Binary search without proper invariant**: might miss the boundary when `mid` is bad but we move `right = mid - 1`, losing the true first bad version.

The chosen invariant (`right = mid` when `mid` is bad) guarantees the boundary is never discarded.

## Complexity Analysis
* **Time Complexity:** `O(log n)` – each iteration halves the interval, and the loop runs at most ⌈log₂ n⌉ times.
* **Space Complexity:** `O(1)` – only a few integer variables are used; recursion is avoided, so no extra stack space.