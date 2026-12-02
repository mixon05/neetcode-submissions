class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = defaultdict(lambda: [None] * len(nums))
        def dfs(i, left):
            if i == len(nums):
                if left:
                    return 0
                return 1
            if dp[left][i] is not None:
                return dp[left][i]
            plus = dfs(i + 1, left - nums[i])
            minus = dfs(i + 1, left + nums[i])
            dp[left][i] = plus + minus
            return dp[left][i]
        return dfs(0, target)