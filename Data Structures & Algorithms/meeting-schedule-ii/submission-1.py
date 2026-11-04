"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        d_l = defaultdict(int)
        for i in intervals:
            d_l[i.start] += 1
            d_l[i.end] -= 1
        
        best = count = 0
        for i in sorted(d_l):
            count += d_l[i]
            best = max(best, count)
        
        return best
        