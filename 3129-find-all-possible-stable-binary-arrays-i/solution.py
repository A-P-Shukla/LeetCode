class Solution:
    def numberOfStableArrays(self, zero: int, one: int, limit: int) -> int:
        MOD = 10**9 + 7

        # dp[z][o][0] = stable arrays with z zeros, o ones, ending in 0
        # dp[z][o][1] = stable arrays with z zeros, o ones, ending in 1
        dp = [[[0, 0] for _ in range(one + 1)] for _ in range(zero + 1)]

        # Base cases: pure-zero or pure-one arrays (valid only if length <= limit)
        for z in range(1, zero + 1):
            if z <= limit:
                dp[z][0][0] = 1
        for o in range(1, one + 1):
            if o <= limit:
                dp[0][o][1] = 1

        for z in range(zero + 1):
            for o in range(one + 1):
                if z == 0 and o == 0:
                    continue

                # Transition for ending in 0 (requires o > 0 to have a preceding 1)
                if o > 0 and z >= 1:
                    dp[z][o][0] = (dp[z - 1][o][0] + dp[z - 1][o][1]) % MOD
                    if z > limit:
                        dp[z][o][0] = (dp[z][o][0] - dp[z - limit - 1][o][1] + MOD) % MOD

                # Transition for ending in 1 (requires z > 0 to have a preceding 0)
                if z > 0 and o >= 1:
                    dp[z][o][1] = (dp[z][o - 1][0] + dp[z][o - 1][1]) % MOD
                    if o > limit:
                        dp[z][o][1] = (dp[z][o][1] - dp[z][o - limit - 1][0] + MOD) % MOD

        return (dp[zero][one][0] + dp[zero][one][1]) % MOD
