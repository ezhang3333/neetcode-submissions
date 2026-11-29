class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charToIndex = {}
        left = 0
        maxLen = 0

        for right, char in enumerate(s):
            if char in charToIndex and charToIndex[char] >= left:
                left = charToIndex[char] + 1
            
            charToIndex[char] = right
            maxLen = max(maxLen, right - left + 1)
        
        return maxLen