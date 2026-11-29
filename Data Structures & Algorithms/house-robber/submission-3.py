class Solution:
    def rob(self, nums: List[int]) -> int:
        numHouses = len(nums)
        cache = [-1] * numHouses

        def dfs(i):
            if i >= numHouses:
                return 0
            
            if cache[i] != -1:
                return cache[i]

            cache[i] = max(nums[i] + dfs(i + 2), dfs(i + 1))
            return cache[i]

        return dfs(0)