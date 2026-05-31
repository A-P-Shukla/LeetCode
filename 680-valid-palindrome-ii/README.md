# 680. Valid Palindrome II

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | Two Pointers, String, Greedy |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/valid-palindrome-ii/](https://leetcode.com/problems/valid-palindrome-ii/) |

## Intuition

This is an extension of the classic palindrome check (problem 125). The twist is we may skip **at most one** character.

**Greedy two-pointer approach:**
- Place `left` at the start and `right` at the end.
- Advance inward while characters match — no deletion needed for matching characters.
- At the **first mismatch**, we must use our one deletion. Two options:
  1. Delete `s[left]` — check if `s[left+1..right]` is a palindrome.
  2. Delete `s[right]` — check if `s[left..right-1]` is a palindrome.
- If either sub-string is a palindrome, return true; otherwise false.

**Why greedily using the deletion at the first mismatch is correct:** Characters that match never need to be deleted — deleting a matching character can only hurt (it creates a new mismatch elsewhere). The first mismatch is where the deletion *must* go. At that point, we try both choices and see if either resolves the problem.

**Why we only need to check one deletion point:** Once we find the mismatch and try both skips, the remaining substring check is a standard palindrome verification with no deletions left. We don't need to recurse further.

**Helper `isPalin(s, i, j)`:** Checks if `s[i..j]` is a palindrome using a simple two-pointer loop. Called at most twice.

## Complexity Analysis

- **Time Complexity:** $O(n)$ — the initial scan runs in $O(n)$, and the two palindrome checks together cover at most $O(n)$ characters.
- **Space Complexity:** $O(1)$ — only pointer variables.
