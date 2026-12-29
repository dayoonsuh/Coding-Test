class Solution:
    def removeCoveredIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x:  (x[0], -x[1]))
        p_start, p_end = intervals[0]
        cnt = 0
        for i in range(1, len(intervals)):
            c_start, c_end = intervals[i]

            if p_start <= c_start and p_end >= c_end:
                cnt += 1
            else:
                p_start, p_end = c_start, c_end
        
        return len(intervals) - cnt

