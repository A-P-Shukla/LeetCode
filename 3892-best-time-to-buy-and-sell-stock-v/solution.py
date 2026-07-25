class Solution:
    def maximumProfit(self, prices: list[int], k: int) -> int:
        n = len(prices)
        # f[j][s]: best profit using at most j transactions, state s
        # s=0: not holding, s=1: bought (long), s=2: sold short (short position)
        NEG_INF = float('-inf')
        f = [[[0, NEG_INF, NEG_INF] for _ in range(k + 1)] for _ in range(n)]

        for j in range(1, k + 1):
            f[0][j][1] = -prices[0]
            f[0][j][2] = prices[0]

        for i in range(1, n):
            for j in range(1, k + 1):
                f[i][j][0] = max(
                    f[i - 1][j][0],
                    f[i - 1][j][1] + prices[i],
                    f[i - 1][j][2] - prices[i],
                )
                f[i][j][1] = max(f[i - 1][j][1], f[i - 1][j - 1][0] - prices[i])
                f[i][j][2] = max(f[i - 1][j][2], f[i - 1][j - 1][0] + prices[i])

        return f[n - 1][k][0]
