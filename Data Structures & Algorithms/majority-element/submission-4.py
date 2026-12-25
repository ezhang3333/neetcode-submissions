class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = defaultdict(int)
        LEN = len(nums)

        for n in nums:
            count[n] +=1

            if count[n] > LEN // 2:
                return n

        # this should never happen
        return -1