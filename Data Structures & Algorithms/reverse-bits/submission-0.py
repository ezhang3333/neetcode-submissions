class Solution:
    def reverseBits(self, n: int) -> int:
        # 0001001 = 1 + 8 = 9
        # 1001000 = 8 + 64 = 72

        # algorithm is first you find length of num (32 in this prob) but 7 in this case:
        # 1 < 0 becomes 1 << (7 - 1 - 0) = 1000
        
        architecture = 32 # 64 in 64-bit arch
        offset = architecture - 1

        result = 0
        for i in range(architecture):
            if n & (1 << i):
                result |= 1 << offset - i

        return result