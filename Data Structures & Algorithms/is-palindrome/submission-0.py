class Solution:
    def isPalindrome(self, s: str) -> bool:
        alphanumericString = ''.join(c.lower() for c in s if c.isalnum())
        lengthOfString = len(alphanumericString)
        
        for index in range(lengthOfString // 2):
            if alphanumericString[index] != alphanumericString[lengthOfString - index - 1]:
                return False
        return True
