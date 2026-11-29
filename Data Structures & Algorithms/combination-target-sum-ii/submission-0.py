class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        result = []
        subset = []

        def backtrack(i, newTarget):
            if newTarget == 0:
                result.append(subset.copy())
                return
            
            if newTarget < 0 or i == len(candidates):
                return
            
            val = candidates[i]
            
            subset.append(val)
            backtrack(i + 1, newTarget - val)

            subset.pop()
            
            while i < len(candidates) - 1 and candidates[i + 1] == candidates[i]:
                i += 1

            backtrack(i + 1, newTarget)

        backtrack(0, target)
        return result