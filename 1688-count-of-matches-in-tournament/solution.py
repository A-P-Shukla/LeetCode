class Solution:
    def numberOfMatches(self, n: int) -> int:
        # Every match eliminates exactly one team.
        # To get from n teams to 1 winner, n-1 teams must be eliminated.
        return n - 1
