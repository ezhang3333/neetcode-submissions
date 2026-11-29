class Solution:
    def rob(self, nums: List[int]) -> int:
        numHouses = len(nums)
        maxPrev, maxPrevPrev = 0, 0

        for i in range(numHouses):
            temp = maxPrevPrev
            maxPrevPrev = maxPrev
            maxPrev = max(maxPrevPrev, temp + nums[i])

        return max(maxPrev, maxPrevPrev) 