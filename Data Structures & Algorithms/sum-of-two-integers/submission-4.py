class Solution:
    def getSum(self, a: int, b: int) -> int:
        # 4 = 100
        # 7 = 111
        
        # gotta be XOR
        # it could be 64 bit but it could also be 32 bit thats technically constant runtime
        architecture = 32
        result = 0
        carry = 0

        for i in range(architecture):
            aBit = (a >> i) & 1
            bBit = (b >> i) & 1

            result |= (aBit ^ bBit ^ carry) << i

            carry = (aBit & bBit) | (carry & (aBit | bBit))

        if result >= (1 << 31):
            result = result - (1 << 32)

        return result