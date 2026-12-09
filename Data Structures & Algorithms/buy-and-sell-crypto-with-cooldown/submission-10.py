class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = defaultdict(lambda: [None] * len(prices))
        def dfs(i, bought):
            if i == len(prices) - 1 and bought:
                return prices[i]
            elif i > len(prices) - 1:
                return 0
            elif dp[bought][i] is not None:
                return dp[bought][i]
            max_profit = 0
            if bought:
                max_profit = max(dfs(i + 1, True), dfs(i + 2, False) + prices[i])
            else:
                max_profit = max(dfs(i + 1, True) - prices[i], dfs(i + 1, False))
            dp[bought][i] = max_profit
            return max_profit
        return dfs(0, False)