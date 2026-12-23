class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        n = len(s)
        word = set(wordDict)
        dp = [False]*(n+1)
        dp[0] = True
        for i in range(1 , n+1):
            for j in range(i):
                if dp[j] and s[j:i] in word:
                    dp[i]=True
                    break
        return dp[-1]