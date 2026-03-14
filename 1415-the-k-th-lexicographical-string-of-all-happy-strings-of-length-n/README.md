# 1415. The k-th Lexicographical String of All Happy Strings of Length n

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | String, Backtracking |
| Date | March 14, 2026 |
| LeetCode Link | [https://leetcode.com/problems/the-k-th-lexicographical-string-of-all-happy-strings-of-length-n/](https://leetcode.com/problems/the-k-th-lexicographical-string-of-all-happy-strings-of-length-n/) |

## Intuition

A "happy string" is defined by two constraints: it only uses characters from the set `{'a', 'b', 'c'}` and no two adjacent characters are identical. We are asked to find the $k$-th such string of length $n$ when sorted lexicographically.

Given the constraints ($n \le 10$, $k \le 100$), the total number of possible happy strings is relatively small. For the first character we have 3 choices; for every subsequent position we have 2 choices (any character from the set except the previous one). The total number of happy strings of length $n$ is $3 \times 2^{n-1}$. For $n = 10$ this is $3 \times 512 = 1536$, well within the limits to generate using backtracking.

**Approach:**
1. Use a recursive backtracking function to build strings character by character.
2. Try characters in lexicographic order (`'a'`, then `'b'`, then `'c'`) at each step to naturally produce strings in sorted order.
3. Keep a global counter and stop as soon as the $k$-th string is found.
4. If the search completes without reaching the $k$-th string, return an empty string.

## Complexity Analysis

- **Time Complexity:** $O(k \cdot n)$ — in the worst case we generate up to $k$ happy strings, each of length $n$. Since both are small (k ≤ 100, n ≤ 10), this is highly efficient.
- **Space Complexity:** $O(n)$ — the recursion stack depth and the string being constructed are both $O(n)$.
