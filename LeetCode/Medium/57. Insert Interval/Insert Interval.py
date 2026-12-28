class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        new_list = []
        new_start, new_end = newInterval
        for i, interval in enumerate(intervals):
            start, end = interval

            if end < new_start:
                new_list.append([start, end])
            elif  start > new_end:
                new_list.append([new_start, new_end])
                return new_list + intervals[i:]
            else:
                new_start = min(new_start, start)
                new_end = max(new_end, end)
        
        new_list.append([new_start, new_end])
        return new_list
