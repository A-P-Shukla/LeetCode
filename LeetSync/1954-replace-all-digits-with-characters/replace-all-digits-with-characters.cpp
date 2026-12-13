inline char shift(char c, char x) {
    return static_cast<char>(c + (x - '0'));
}

string replaceDigits(string s) {
    for (size_t i = 1; i < s.size(); i += 2) {
        s[i] = shift(s[i - 1], s[i]);
    }
    return s;
}

class Solution {
public:
    string replaceDigits(string s) {
        return ::replaceDigits(std::move(s));
    }
};