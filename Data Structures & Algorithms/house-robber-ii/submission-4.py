class Solution:
    def rob(self, nums: List[int]) -> int:
        numHouses = len(nums)

        if numHouses == 1:
            return nums[0]

        robFirstCache = [-1] * numHouses
        skipFirstCache = [-1] * numHouses
    
        # rob first house
        def dfs(i, skipFirst) -> int:
            if i >= numHouses - 1 and not skipFirst:
                return 0
            elif i >= numHouses and skipFirst:
                return 0

            if robFirstCache[i] != -1 and not skipFirst:
                return robFirstCache[i]
            elif skipFirstCache[i] != -1 and skipFirst:
                return skipFirstCache[i]
            
            cachedVal = max(nums[i] + dfs(i + 2, skipFirst), dfs(i + 1, skipFirst))
            if skipFirst:
                skipFirstCache[i] = cachedVal
                return skipFirstCache[i]
            else:
                robFirstCache[i] = cachedVal
                return robFirstCache[i]
    

        return max(dfs(0, False), dfs(1, True))