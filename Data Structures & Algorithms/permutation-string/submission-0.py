from collections import defaultdict

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        charCount = defaultdict(int)
        missingCharacters = len(s1)

        for char in s1:
            charCount[char] += 1

        left = 0

        for right in range(len(s2)):
            if charCount[s2[right]] > 0:
                missingCharacters -= 1
            charCount[s2[right]] -= 1

            while right - left + 1 > len(s1):
                charCount[s2[left]] += 1
                if charCount[s2[left]] > 0:
                    missingCharacters += 1
                left += 1
            
            if missingCharacters == 0:
                return True        

        return False
            
        