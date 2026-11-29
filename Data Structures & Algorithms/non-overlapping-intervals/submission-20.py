class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        compareIdx = 0
        count = 0
        
        for i in range(1, len(intervals)):
            if intervals[compareIdx][1] > intervals[i][0]:
                count += 1
                if intervals[compareIdx][1] > intervals[i][1]:
                    compareIdx = i
            else:
                compareIdx = i

        return count