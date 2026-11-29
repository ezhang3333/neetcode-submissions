class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        sumWithoutZero = 1
        zeroCount = 0
        for val in nums:
            if val != 0:
                sumWithoutZero *= val
            else:
                zeroCount += 1
            
        productOfArr = [0] * len(nums)
        if zeroCount == 1:
            for index, val in enumerate(nums):
                if val == 0:
                    productOfArr[index] = sumWithoutZero
        elif zeroCount >= 1:
            return productOfArr
        else:
            for index, val in enumerate(nums):
                productOfArr[index] = int(sumWithoutZero / val)
        
        return productOfArr