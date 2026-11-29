class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        endIndex = {}

        for idx, char in enumerate(s):
            endIndex[char] = idx
        
        res = []
        size = end = 0
        for i, c in enumerate(s):
            size += 1
            end = max(end, endIndex[c])

            if i == end:
                res.append(size)
                size = 0
            
        return res