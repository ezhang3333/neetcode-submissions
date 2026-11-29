class Solution:
    def rob(self, nums: List[int]) -> int:
        numHouses = len(nums)

        if numHouses == 1:
            return nums[0]

        robFirstCache = [-1] * numHouses
        skipFirstCache = [-1] * numHouses
    
        # rob first house
        def dfsFirst(i) -> int:
            if i >= numHouses - 1:
                return 0

            if robFirstCache[i] != -1:
                return robFirstCache[i]
            
            robFirstCache[i] = max(nums[i] + dfsFirst(i + 2), dfsFirst(i + 1))
            return robFirstCache[i]
        
        def dfsSkip(j) -> int:
            if j >= numHouses:
                return 0
            
            if skipFirstCache[j] != -1:
                return skipFirstCache[j]
            
            skipFirstCache[j] = max(nums[j] + dfsSkip(j + 2), dfsSkip(j + 1))
            return skipFirstCache[j]

        return max(dfsSkip(1), dfsFirst(0))