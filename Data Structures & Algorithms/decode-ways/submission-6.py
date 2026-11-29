class Solution:
    def numDecodings(self, s: str) -> int:
        if s[0] == "0":
            return 0

        # dp[i]: num decodings at s[i:]
        prevPrev, prev = 0, 1

        for i in range(1, len(s) + 1):
            temp = 0
            if s[i - 1] != "0":
                temp += prev
            
            if i >= 2 and "10" <= s[i - 2] + s[i - 1] <= "26":
                temp += prevPrev
            
            prevPrev = prev
            prev = temp
            
        return prev