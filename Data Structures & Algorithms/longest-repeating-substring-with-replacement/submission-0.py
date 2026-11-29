from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        windowDict = defaultdict(int)
        left = 0
        maxCharCount = 0

        for right, char in enumerate(s):
            windowDict[char] += 1
            maxFreq = max(windowDict.values())
            windowLen = right - left + 1

            while windowLen - maxFreq > k and left < right:
                windowDict[s[left]] -= 1
                windowLen -= 1
                left += 1
                maxFreq = max(windowDict.values())
            
            res = max(res, windowLen)

        return res
