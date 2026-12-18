from functools import cache

class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total = sum(nums)
        if total % k != 0:
            return False

        subsetVal = total // k
        nums.sort(reverse=True)

        @cache
        def backtrack(mask, subsetSum, remainingK):
            if remainingK == 1:
                return True

            for i in range(len(nums)):
                if mask & (1 << i):
                    continue

                newSum = subsetSum + nums[i]

                if newSum > subsetVal:
                    continue

                newMask = mask | (1 << i)

                if newSum == subsetVal:
                    if backtrack(newMask, 0, remainingK - 1):
                        return True
                else:
                    if backtrack(newMask, newSum, remainingK):
                        return True

            return False

        return backtrack(0, 0, k)