class Solution:
    def countBits(self, n: int) -> List[int]:
        # 0 = (0) = 0
        # 1 = (1) = 1
        # sum = 1

        # 2 = (10) = 1
        # 3 = (11) = 2
        # sum = 3

        # 4 = (100) = 1
        # 5 = (101) = 2
        # 6 = (110) = 2
        # 7 = (111) = 3
        # sum = 8

        # 8 = (1000) = 1
        # 9 = (1001) = 2
        # 10 = (1010) = 2
        # 11 = (1011) = 3
        # 12 = (1100) = 2
        # 13 = (1101) = 3
        # 14 = (1110) = 3
        # 15 = (1111) = 4
        # sum = 
        output = [0] * (n + 1)

        def numOnes(num):
            count = 0
            for i in range(32):
                if num & (1 << i):
                    count +=1
            
            return count

        for i in range(n + 1):
            output[i] = numOnes(i)
        
        return output
