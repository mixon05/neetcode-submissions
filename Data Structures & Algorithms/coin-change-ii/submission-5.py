class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = defaultdict(lambda: [None] * len(coins))
        def dfs(i, rem):
            if rem == 0:
                return 1
            elif rem < 0:
                return 0
            elif i == len(coins):
                return 0
            elif dp[rem][i] is not None:
                return dp[rem][i]
            
            with_coin = dfs(i, rem - coins[i])
            without_coin = dfs(i + 1, rem)
            dp[rem][i] = with_coin + without_coin 
            return dp[rem][i]
        return dfs(0, amount)