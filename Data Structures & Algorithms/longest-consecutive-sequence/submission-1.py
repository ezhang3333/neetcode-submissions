class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        startVals = []
        for val in numSet:
            if val - 1 not in numSet:
                startVals.append(val)
        
        longestSeq = 0
        for start in startVals:
            count = 1
            while start + 1 in numSet:
                count += 1
                start = start + 1
            longestSeq = max(longestSeq, count)
        
        return longestSeq