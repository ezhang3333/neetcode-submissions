class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_index = {}
        maxLen = 0
        left = 0
        
        for right, char in enumerate(s):
            if char in char_index and char_index[char] >= left:
                left = char_index[char] + 1
            
            char_index[char] = right
            maxLen = max(maxLen, right - left + 1)
        
        return maxLen