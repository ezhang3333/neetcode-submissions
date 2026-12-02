class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        start, end = 0, len(nums) - 1
        zeroIdx = 0

        while start <= end:
            if nums[start] == 0:
                nums[start], nums[zeroIdx] = nums[zeroIdx], nums[start]
                zeroIdx += 1
                start += 1
            elif nums[start] == 2:
                nums[end], nums[start] = nums[start], nums[end]
                end -= 1
            else:
                start += 1