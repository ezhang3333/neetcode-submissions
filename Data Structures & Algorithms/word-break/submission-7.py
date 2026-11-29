class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # dp[i] = can we use some combination of wordDicts to create the stirng str[:i]

        numS = len(s)
        dp = [False] * (numS + 1)
        dp[0] = True

        for i in range(1, numS + 1):
            if dp[i] and s[i:] in wordDict:
                dp[numS] = True
                break

            for j in range(i):
                if dp[j] and s[j:i] in wordDict:
                    dp[i] = True
                    break

        return dp[numS]