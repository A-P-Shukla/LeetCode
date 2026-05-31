class Solution {
public:
    /**
     * @brief Returns the total number of matches played in a tournament of n teams.
     * Key insight: every match eliminates exactly one team.
     * To eliminate n-1 teams from n, exactly n-1 matches are played.
     */
    int numberOfMatches(int n) {
        return n - 1;
    }
};
