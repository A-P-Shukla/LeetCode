# 1880. Check if Word Equals Summation of Two Words

| Property | Value |
| --- | --- |
| Difficulty | Easy |
| Topics | String |
| Date | May 31, 2026 |
| LeetCode Link | [https://leetcode.com/problems/check-if-word-equals-summation-of-two-words/](https://leetcode.com/problems/check-if-word-equals-summation-of-two-words/) |

## Intuition

Each letter maps to a digit: `'a'` → 0, `'b'` → 1, …, `'j'` → 9. A word is then interpreted as a decimal number where each letter is one digit. For example `"aab"` → `0 * 100 + 0 * 10 + 1 = 1`.

**Conversion — digit-by-digit accumulation:**
Process each character left to right, maintaining a running number:
```
num = num * 10 + (c - 'a')
```
This is the standard way to build an integer from its digits without using `stoi` or powers of 10 explicitly. After processing all characters, `num` is the numeric value of the word.

**Why this works:** At each step, shifting the accumulated value left by one decimal place (`* 10`) makes room for the next digit. Since digits are 0–9 and words are at most length 7, the result fits comfortably in a 32-bit integer.

We convert all three words and check `value(firstWord) + value(secondWord) == value(targetWord)`.

## Complexity Analysis

- **Time Complexity:** $O(n)$ where $n$ is the total number of characters across all three words.
- **Space Complexity:** $O(1)$ — only three integer accumulators.
