class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = defaultdict(lambda: [None] * (amount + 1))
        def dfs(i, rem):
            if rem == 0:
                return 1
            elif rem < 0:
                return 0
            elif i == len(coins):
                return 0
            elif dp[i][rem]:
                return dp[i][rem]
            
            with_coin = dfs(i, rem - coins[i])
            without_coin = dfs(i + 1, rem)
            dp[i][rem] = with_coin + without_coin 
            return dp[i][rem]
        return dfs(0, amount)