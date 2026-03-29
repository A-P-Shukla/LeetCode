class Solution:
    def canBeEqual(self, s1: str, s2: str) -> bool:
        # Strings have fixed length 4.
        # Even indices {0, 2} and odd indices {1, 3} are independent swap groups.
        # Check if the pair at even positions can match (in either order)
        even_match = (
            (s1[0] == s2[0] and s1[2] == s2[2]) or
            (s1[0] == s2[2] and s1[2] == s2[0])
        )
        # Check if the pair at odd positions can match (in either order)
        odd_match = (
            (s1[1] == s2[1] and s1[3] == s2[3]) or
            (s1[1] == s2[3] and s1[3] == s2[1])
        )
        return even_match and odd_match
