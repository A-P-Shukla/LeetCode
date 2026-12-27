#include <string>

class Solution {
public:
    // Returns the current traffic signal color based on the remaining timer.
    std::string trafficSignalColor(int timer) {
        if (timer == 0) {
            return "Green";
        }
        if (timer == 30) {
            return "Orange";
        }
        if (30 < timer && timer <= 90) {
            return "Red";
        }
        return "Invalid";
    }
};