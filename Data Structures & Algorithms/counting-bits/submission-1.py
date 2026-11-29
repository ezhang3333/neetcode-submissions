class Solution:
    def countBits(self, n: int) -> List[int]:
        output = [0] * (n + 1)

        def numOnes(num):
            count = 0
            for i in range(32):
                if num & (1 << i):
                    count +=1
            
            return count

        for i in range(n + 1):
            count = 0
            for j in range(32):
                if i & (1 << j):
                    count +=1

            output[i] = count
        
        return output
