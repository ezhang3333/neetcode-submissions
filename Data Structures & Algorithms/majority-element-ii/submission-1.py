class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        res = []
        threshold = len(nums) // 3
        count = {}

        for num in nums:
            if num in count:
                count[num] +=1
            else:
                count[num] = 1
            
        for val, count in count.items():
            if count > threshold:
                res.append(val)
        
        return res