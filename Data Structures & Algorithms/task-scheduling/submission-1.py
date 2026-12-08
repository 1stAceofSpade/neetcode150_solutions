class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        look = {}
        mx=1
        count = 0
        for task in tasks:
            if task in look:
                look[task]+=1
            else:
                look[task]=1
            mx = max(mx , look[task])
            count+=1
        mxx=0
        for key,val in look.items():
            if val==mx:
                mxx+=1
        return max(count , (mx-1)*(n+1) + mxx)