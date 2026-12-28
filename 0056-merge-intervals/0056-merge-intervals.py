class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda x: x[0])
        merged = [intervals[0]]

        for interval in intervals:
            start, end = interval
            prev_start, prev_end = merged[-1]

            if prev_end >= start:
                merged[-1] = [min(start, prev_start), max(end, prev_end)]
            else:
                merged.append(interval)
        
        return merged
        