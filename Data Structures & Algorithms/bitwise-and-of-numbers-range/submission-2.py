class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        res = 0

        for i in range(32):
            a = left >> i
            b = right >> i

            if a == b and a & 1:
                res |= 1 << i
            
        return res