class Solution:
    def numberOfStableArrays(self, zero: int, one: int, limit: int) -> int:
        MOD = 10**9 + 7

        # dp[i][j][0] = stable arrays with i zeros, j ones, ending in 0
        # dp[i][j][1] = stable arrays with i zeros, j ones, ending in 1
        dp = [[[0, 0] for _ in range(one + 1)] for _ in range(zero + 1)]

        for i in range(zero + 1):
            for j in range(one + 1):
                if i == 0 and j == 0:
                    continue

                if j == 0:
                    dp[i][0][0] = 1 if i <= limit else 0
                    continue

                if i == 0:
                    dp[0][j][1] = 1 if j <= limit else 0
                    continue

                # Ending in 0: extend from dp[i-1][j][0] + dp[i-1][j][1],
                # subtract the over-limit case dp[i-limit-1][j][1]
                val0 = dp[i - 1][j][0] + dp[i - 1][j][1]
                if i > limit:
                    val0 -= dp[i - limit - 1][j][1]
                dp[i][j][0] = val0 % MOD

                # Ending in 1: symmetric
                val1 = dp[i][j - 1][0] + dp[i][j - 1][1]
                if j > limit:
                    val1 -= dp[i][j - limit - 1][0]
                dp[i][j][1] = val1 % MOD

        return (dp[zero][one][0] + dp[zero][one][1]) % MOD
