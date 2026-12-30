class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = Counter(arr)

        distinct_seen = 0
        for s in arr:
            if freq[s] == 1:
                distinct_seen += 1
                if distinct_seen == k:
                    return s
        return ""