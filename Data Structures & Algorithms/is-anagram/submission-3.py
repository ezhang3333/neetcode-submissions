class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        tList = list(t)
        for char in s:
            if char in tList:
                tList.remove(char)
            else:
                return False
        return True
        