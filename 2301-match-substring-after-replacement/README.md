# 2301. Match Substring After Replacement
| Property | Value |
| --- | --- |
| Difficulty | Hard |
| Topics | Array, Hash Table, String, String Matching |
| Date | 2026-12-09 |
| LeetCode Link | https://leetcode.com/problems/match-substring-after-replacement/ |

## Intuition & Approach
The operation can be applied independently to each character of **sub**.  
For a position *i* in *sub* we have a finite set of characters it may become:

* the original character `sub[i]` (no replacement)  
* any `new` such that a mapping `[sub[i], new]` exists

Because a character can be replaced **at most once**, we never need to consider chains of replacements – a single lookup per original character is sufficient.

Consequently the problem reduces to classic sliding‑window pattern matching where the pattern character is a **set** of admissible symbols rather than a single one.

Algorithm steps:
1. Build a dictionary `allowed[old] = {new1, new2, …}` from `mappings`.  
   `allowed` contains only the *new* characters; the original character is always implicitly allowed.
2. For every possible start index `st` in `s` (0 … `|s|‑|sub|`):
   * Compare the window `s[st … st+|sub|-1]` with `sub`.  
   * For each offset `j`, the check succeeds if `s[st+j] == sub[j]` **or** `s[st+j]` belongs to `allowed[sub[j]]`.
   * If all positions succeed, we have found a viable transformation → return `true`.
3. If no window matches, return `false`.

Why not use sophisticated string‑matching (KMP, rolling hash)?
* Those algorithms assume a single deterministic character per pattern position.
* Introducing per‑position sets destroys the linear‑time guarantee without a substantial gain, because the input limits (`≤5000`) make the naïve `O(|s|·|sub|)` scan comfortably fast (≈25 million character comparisons at worst).

Thus a direct double loop is both simplest and optimal for the given constraints.

## Complexity Analysis
*Time*: `O(|s| · |sub|)` – each window of length `|sub|` is examined once. With the maximum sizes (`5000·5000`) this is ≤ 25 M operations.  
*Space*: `O(σ)` where `σ` is the number of distinct characters appearing as an `old` value (≤ 62 alphanumerics). The auxiliary structures are a hash map of sets and a few indices → effectively constant extra space.