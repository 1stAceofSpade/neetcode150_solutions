class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}
        def get_coins(cur):
            if cur<0:
                return float('inf')
            if cur==0:
                return 0
            if cur in memo:
                return memo[cur]
            best = float('inf')
            for coin in coins:
                best = min(best , 1+get_coins(cur - coin))
            memo[cur]=best
            return best
        ans = get_coins(amount)
        return -1 if ans==float('inf') else ans