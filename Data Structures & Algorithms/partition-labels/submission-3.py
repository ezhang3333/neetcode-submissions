class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        endIndex = {}
        for i, c in enumerate(s):
            endIndex[c] = i
        
        res = []
        size = end = 0
        for idx, char in enumerate(s):
            size += 1
            end = max(end, endIndex[char])

            if idx == end:
                res.append(size)
                size = 0

        return res