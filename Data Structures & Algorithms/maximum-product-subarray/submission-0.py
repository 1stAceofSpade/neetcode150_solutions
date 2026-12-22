class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        prod1 = 1
        ans = 0
        n = len(nums)   
        if n==1:
            return nums[0]    
        for i in range(n):
            prod1*=nums[i]
            ans = max(ans , prod1)
            if prod1==0:
                prod1=1
        prod1 = 1
        for i in range(n-1 , -1 , -1):
            prod1*=nums[i]
            ans = max(ans , prod1)
            if prod1==0:
                prod1=1
        return ans