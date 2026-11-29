class Solution:
    #Space = O(n)
    #Time = O(n^2)
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        cMap = {}
        for char in t:
            if char not in cMap:
                cMap[char] = 1
            else:
                cMap[char] += 1

        for char in s:
            if char in cMap and cMap[char] > 0:
                cMap[char] -= 1
            else:
                return False
        
        return True
        