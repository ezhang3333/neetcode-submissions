class Solution:
    def jump(self, nums: List[int]) -> int:
        farthest = 0
        currPos = 0
        jumps = 0
        
        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])

            if i == currPos:
                jumps += 1
                currPos = farthest
        return jumps