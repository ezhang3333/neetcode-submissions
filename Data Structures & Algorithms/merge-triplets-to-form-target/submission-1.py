class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        maxVals = [0] * len(target)

        for triple in triplets:
            a, b, c = triple[0], triple[1], triple[2]

            if a > target[0] or b > target[1] or c > target[2]:
                continue
            else:
                maxVals[0] = max(maxVals[0], a)
                maxVals[1] = max(maxVals[1], b)
                maxVals[2] = max(maxVals[2], c)        

        return maxVals == target