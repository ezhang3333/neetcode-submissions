class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        idxToRemove = set()
        List.sort(intervals)

        for i in range(len(intervals) - 1):
            if intervals[i][1] >= intervals[i + 1][0]:
                intervals[i + 1] = [
                    min(intervals[i][0], intervals[i + 1][0]),
                    max(intervals[i][1], intervals[i + 1][1])
                ]
                idxToRemove.add(i)

        res = []
        for i in range(len(intervals)):
            if i not in idxToRemove:
                res.append(intervals[i])
        return res