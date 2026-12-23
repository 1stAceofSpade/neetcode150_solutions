
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        sub = []
        def bisect_left(sub , x):
            l , r = 0 , len(sub)-1
            while l<r:
                mid = (l+r)//2
                if sub[mid]>=x:
                    r=mid
                else:
                    l=mid+1
            return l

        for i in range(n):
            x = nums[i]
            if len(sub)==0 or sub[-1]<x:
                sub.append(x)
            else:
                idx = bisect_left(sub , x)
                sub[idx]=x
        return len(sub)