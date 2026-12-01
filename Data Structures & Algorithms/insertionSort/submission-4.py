# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        if not pairs:
            return []

        res = [pairs.copy()]
        iteration = pairs.copy()

        for i in range(1, len(pairs)):
            j = i

            while j > 0 and iteration[j].key < iteration[j - 1].key:
                iteration[j], iteration[j - 1] = iteration[j - 1], iteration[j]
                j -= 1
        
            res.append(iteration.copy())
        return res
