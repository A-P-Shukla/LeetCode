class Solution:
    def minFlips(self, s: str) -> int:
        n = len(s)
        doubled = s + s

        # Track mismatches against both alternating patterns in a sliding window of size n
        diff1 = 0  # mismatches with pattern starting '0': 010101...
        diff2 = 0  # mismatches with pattern starting '1': 101010...
        min_flips = n

        for i in range(2 * n):
            expected1 = '0' if i % 2 == 0 else '1'
            expected2 = '1' if i % 2 == 0 else '0'

            if doubled[i] != expected1:
                diff1 += 1
            if doubled[i] != expected2:
                diff2 += 1

            # Remove the character that slides out of the window
            if i >= n:
                left = i - n
                if doubled[left] != ('0' if left % 2 == 0 else '1'):
                    diff1 -= 1
                if doubled[left] != ('1' if left % 2 == 0 else '0'):
                    diff2 -= 1

            # Once we have a full window, update the answer
            if i >= n - 1:
                min_flips = min(min_flips, diff1, diff2)

        return min_flips
