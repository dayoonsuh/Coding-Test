class Solution:
    def intervalIntersection(self, firstList: list[list[int]], secondList: list[list[int]]) -> list[list[int]]:
        i, j = 0, 0
        n, m = len(firstList), len(secondList)
        intersection = []

        while i < n and j < m:
            first, second = firstList[i], secondList[j]
            intersect = [max(first[0], second[0]), min(first[1], second[1])]

            if intersect[0] <= intersect[1]:
                intersection.append(intersect)

            if first[1] < second[1]:
                i += 1
            else:
                j += 1
        return intersection
