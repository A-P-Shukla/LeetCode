class Solution:
    def numFactoredBinaryTrees(self, arr: list[int]) -> int:
        MOD = 10 ** 9 + 7
        arr.sort()
        dp: dict[int, int] = {}

        for i, root in enumerate(arr):
            dp[root] = 1
            for j in range(i):
                lc = arr[j]
                if root % lc == 0:
                    rc = root // lc
                    if rc in dp:
                        dp[root] += dp[lc] * dp[rc]

        return sum(dp.values()) % MOD
