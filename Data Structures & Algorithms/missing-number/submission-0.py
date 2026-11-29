class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # xor means:
        # 1 and 1 => 0
        # 1 and 0 => 1

        result = 0
        for i in range(len(nums)):
            result ^= (i + 1)
            result ^= nums[i]

        return result