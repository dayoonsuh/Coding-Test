class Solution:
    def maxArea(self, height: List[int]) -> int:
        max_area = -1
        start, end = 0, len(height) - 1
        while start != end:
            width = end-start
            if height[start] < height[end]:
                low_height = height[start]
                area = width * low_height
                start += 1
            else:
                low_height = height[end]
                area = width * low_height
                end -= 1

            if area > max_area:
                max_area = area

        return max_area