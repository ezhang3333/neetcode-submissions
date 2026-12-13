class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        curr = columnNumber
        numToChar = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        res = ""

        while curr > 0:
            curr -= 1
            digit = curr % 26
            curr = curr // 26

            res = (numToChar[digit]) + res
        
        return res