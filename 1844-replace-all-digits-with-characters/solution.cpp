#include <bits/stdc++.h>
using namespace std;

/**
 * @brief Shifts character c forward by x positions in the alphabet.
 *        Precondition: result does not exceed 'z'.
 *
 * @param c Lowercase letter.
 * @param x Digit character representing a non‑negative integer (0‑9).
 * @return Shifted character.
 */
inline char shift(char c, char x) {
    return static_cast<char>(c + (x - '0'));
}

/**
 * @brief Replaces every digit in the string with the result of shift operation.
 *
 * @param s Input string satisfying the even‑letter/odd‑digit pattern.
 * @return Modified string after all replacements.
 */
string replaceDigits(string s) {
    for (size_t i = 1; i < s.size(); i += 2) {
        s[i] = shift(s[i - 1], s[i]);
    }
    return s;
}

/* LeetCode entry point */
class Solution {
public:
    string replaceDigits(string s) {
        return ::replaceDigits(std::move(s));
    }
};