"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if len(intervals) <= 1:
            return True
        intervals = sorted(intervals, key=lambda itv: itv.start)
        minStart, maxEnd = intervals[0].start, intervals[0].end

        for i in range(1, len(intervals)):
            s = intervals[i].start
            e = intervals[i].end

            if s < maxEnd:
                return False
            
            minStart = min(minStart, s)
            maxEnd = max(maxEnd, e)
        
        return True