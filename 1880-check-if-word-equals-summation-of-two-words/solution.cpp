#include <string>

using namespace std;

class Solution {
public:
    /**
     * @brief Checks if the numeric value of firstWord + secondWord == targetWord.
     * Each letter maps to a digit: 'a'->0, 'b'->1, ..., 'j'->9.
     */
    bool isSumEqual(string firstWord, string secondWord, string targetWord) {
        return toNum(firstWord) + toNum(secondWord) == toNum(targetWord);
    }

private:
    int toNum(const string& word) {
        int num = 0;
        for (char c : word) num = num * 10 + (c - 'a');
        return num;
    }
};
