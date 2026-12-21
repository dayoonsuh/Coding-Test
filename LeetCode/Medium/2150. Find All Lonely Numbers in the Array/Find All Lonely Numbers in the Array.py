class Solution:
    def findLonely(self, nums: list[int]) -> list[int]:
        d = {}
        for i in range(len(nums)):
            if nums[i] not in d:
                d[nums[i]] = 1
            else:
                d[nums[i]] += 1
        answer = []
        for key in d.keys():
            if d[key] == 1 and (key-1) not in d and (key+1) not in d:
                answer.append(key)

        return answer
        