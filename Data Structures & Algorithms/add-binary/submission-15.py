class Solution:
    def addBinary(self, a: str, b: str) -> str:
        one, two = len(a) - 1, len(b) - 1
        carry = 0
        res = ""
        while one >= 0 and two >= 0:
            total = int(a[one]) + int(b[two]) + carry
            bit = 1 if total % 2 != 0 else 0
            carry = 1 if total >= 2 else 0
            
            res = str(bit) + res
            one -= 1
            two -= 1
        
        if one >= 0:
            while one >= 0:
                newTotal = int(a[one]) + carry
                bit = 1 if newTotal == 1 else 0
                carry = 1 if newTotal == 2 else 0
                res = str(bit) + res
                one -= 1

        if two >= 0:
            while two >= 0:
                newTotal = int(b[two]) + carry
                bit = 1 if newTotal == 1 else 0
                carry = 1 if newTotal == 2 else 0
                res = str(bit) + res
                two -=1

        if carry == 1:
            res = str(carry) + res

        return res