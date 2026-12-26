class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        l = len(nums)
        total = sum(nums)
        if (total - target)%2!=0 or abs(target)>total:
            return 0
        else:
            goal = (total - target)//2
        dp = [[0]*(l+1) for _ in range(goal + 1)]
        dp[goal][l] = 1
        for n in range(l-1 , -1 , -1):
            for w in range(goal+1):
                skip = dp[w][n+1]
                take = dp[w+nums[n]][n+1] if w+nums[n]<=goal else 0
                dp[w][n] = skip + take
        return dp[0][0]