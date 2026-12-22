class Solution:
    def longestPalindrome(self, s: str) -> str:
        longest = 0
        n = len(s)
        ans = ""
        for i in range(n):
            l , r = i , i
            best1 = ""
            while l>=0 and r<n and s[l]==s[r]:
                if best1=="":
                    best1 = s[l]
                else:
                    best1 = s[l] + best1 + s[r]
                l-=1
                r+=1
            l , r = i , i+1
            best2 = ""
            while l>=0 and r<n and s[l]==s[r]:
                best2 = s[l]+best2+s[r]
                l-=1
                r+=1
            res = best1 if len(best1)>len(best2) else best2
            ans = res if len(res)>len(ans) else ans
        return ans