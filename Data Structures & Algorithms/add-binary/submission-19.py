class Solution:
    def addBinary(self, a: str, b: str) -> str:
        one, two = len(a) - 1, len(b) - 1
        carry = 0
        res = ""
        while one >= 0 or two >= 0 or carry:
            valOne = int(a[one]) if one >= 0 else 0
            valTwo = int(b[two]) if two >= 0 else 0

            total = valOne + valTwo + carry
            bit = 1 if total % 2 != 0 else 0
            carry = 1 if total >= 2 else 0
            
            res = str(bit) + res
            if one >= 0:
                one -= 1
            if two >= 0:
                two -= 1

        return res