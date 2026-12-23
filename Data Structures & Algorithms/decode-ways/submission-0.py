class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        mem = {}
        def decode(i):
            if i==n:
                return 1
            if s[i]=='0':
                return 0
            if i in mem:
                return mem[i]
            ways = decode(i+1)
            if i+1<n and (s[i]=='1' or (s[i]=='2' and s[i+1]<='6')):
                ways += decode(i+2)
            mem[i] = ways
            return ways
        ans = decode(0)
        return ans