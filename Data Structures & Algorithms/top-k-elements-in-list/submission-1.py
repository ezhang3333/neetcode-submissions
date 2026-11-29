from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numberToFreq = defaultdict(int)

        for val in nums:
            numberToFreq[val] += 1
        
        arr = []
        for num, count in numberToFreq.items():
            arr.append([count, num])

        arr.sort()

        res = []
        arrLen = len(arr)
        for i in range(k):
            res.append(arr[arrLen - i - 1][1])

        return res