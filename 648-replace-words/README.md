# 648. Replace Words

| Property | Value |
| --- | --- |
| Difficulty | Medium |
| Topics | Array, Hash Table, String, Trie |
| Date | August 25, 2026 |
| LeetCode Link | [https://leetcode.com/problems/replace-words/](https://leetcode.com/problems/replace-words/) |

## Intuition

The solution replaces each word in the sentence with the **shortest root** (prefix) from the dictionary that starts it. If no root matches, the word is kept as-is.

**Algorithm:**
1. Load all dictionary roots into an `unordered_set` for $O(1)$ average lookup.
2. Split the sentence into words using `stringstream`.
3. For each word, call `findroot`: try every prefix of length 1, 2, …, up to the word's length. Return the first prefix found in the set, or the full word if none matches. Trying shortest prefixes first guarantees the shortest root is chosen.
4. Concatenate results with spaces, removing the trailing space.

## Complexity Analysis

- **Time Complexity:** $O(D \cdot L + W \cdot L^2)$ — where $D$ = dictionary size, $W$ = words in sentence, $L$ = max word length. Each word's `substr` calls are $O(L)$ each and there are $O(L)$ of them.
- **Space Complexity:** $O(D \cdot L)$ — the hash set stores all dictionary roots.
