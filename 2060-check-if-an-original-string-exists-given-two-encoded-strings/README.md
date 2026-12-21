# 2060. Check if an Original String Exists Given Two Encoded Strings

| Property | Value |
| --- | --- |
| Difficulty | Hard |
| Topics | String, Dynamic Programming |
| Date | 2026-12-21 |
| LeetCode Link | https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/ |

## Intuition & Approach
The encoding process replaces *whole* substrings by their **length written as a decimal string**.  
Consequently an encoded string consists of two kinds of tokens:

* **Letter token** – a single lower‑case character that must match the same character in the original string.
* **Number token** – a maximal consecutive block of digits (1 … 3 digits by constraint) that denotes a *wildcard* of exactly that many arbitrary letters.

The problem thus reduces to: *Can we interleave the two token streams so that the total number of concrete letters matched on both sides is identical at every point?*  

A naïve back‑track that tries every possible split of the original string is exponential. The crucial observation is that we never need to know the actual letters produced by a number token – only how many positions it "covers". Hence the state of the matching process can be summarised by three variables:

* `i` – current index in `s1`.
* `j` – current index in `s2`.
* `diff` – **pending length imbalance** `= (unmatched characters contributed by s1) - (unmatched characters contributed by s2)`.  
  * `diff > 0`  → we have `diff` extra letters from `s1` that must be consumed by upcoming tokens of `s2`.  
  * `diff < 0`  → symmetric, extra letters from `s2`.  
  * `diff == 0` → both sides are perfectly aligned; the next step must consume tokens from *both* strings simultaneously.

From any state we deterministically know which moves are legal:

* If `diff > 0` we **must** consume something from `s2` (either a letter decreasing `diff` by 1 or a number increasing `diff` negatively).
* If `diff < 0` we must consume from `s1`.
* If `diff == 0` we may:
  * Match a pair of equal letters.
  * Expand a number token on one side, turning the situation into `diff != 0`.

Because each digit block is a *single* token, parsing is O(1) per position. The search space is bounded by `|s1| * |s2| * (max possible diff)`. The maximum total length contributed by numbers is ≤ 999 × 40, but with the given limits the absolute `diff` never exceeds 400, thus the state space is ≤ 40 × 40 × 801 ≈ 1.3 M – easily tractable.

We memoise visited states (`i, j, diff`) to avoid recomputation, yielding a classic DFS + memoisation solution (i.e. DP over the three‑dimensional state space).

### Why simpler DP fails
A 2‑dimensional DP (`i, j`) that only records “can the prefixes match” cannot capture the *pending length* created by numbers, because a number may represent many future letters whose concrete identity is unknown until the opposite side supplies them. The extra dimension `diff` is indispensable.

## Complexity Analysis
* **Time:** Each state is processed once; for each state we perform O(1) work (parse at most one number token, compare at most one pair of letters).  
  \[
  O(|s_1|\cdot|s_2|\cdot D) \le O(40 \times 40 \times 801) \approx O(1.3 \times 10^{6})
  \]
* **Space:** Memoisation set stores at most the same number of states, plus recursion depth ≤ |s1|+|s2|.  
  \[
  O(|s_1|\cdot|s_2|\cdot D) \text{ auxiliary space}
  \]

Both bounds comfortably satisfy the constraints.