class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        def allTwoSum(nums, target):
            numToIndex = {}
            for index, val in enumerate(nums):
                if val not in numToIndex.keys():
                    numToIndex[val] = index

            twoSums = []
            seen = set()
            for index, val in enumerate(nums):
                complement = target - val
                if complement in numToIndex.keys() and numToIndex[complement] != index:
                    pair = tuple(sorted([complement, val]))
                    if pair not in seen:
                        twoSums.append((complement, val))
                        seen.add(pair)
            return twoSums

        threeSums = []
        seen_triplets = set()
        for i in range(len(nums) - 2):
            twoSums = allTwoSum(nums[i+1:], -nums[i])
            
            for twoSumPair in twoSums:
                triplet = tuple(sorted([nums[i], twoSumPair[0], twoSumPair[1]]))
                if triplet not in seen_triplets:
                    threeSums.append([nums[i], twoSumPair[0], twoSumPair[1]])
                    seen_triplets.add(triplet)
        return threeSums
