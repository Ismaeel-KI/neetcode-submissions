"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        s_t = sorted([i.start for i in intervals])
        e_t = sorted([i.end for i in intervals])

        best = count = 0
        s = e = 0 
        
        while s < len(intervals):
            if s_t[s] < e_t[e]:
                s += 1
                count += 1
            else:
                e += 1
                count -= 1
            best = max(best, count)

        return best
        