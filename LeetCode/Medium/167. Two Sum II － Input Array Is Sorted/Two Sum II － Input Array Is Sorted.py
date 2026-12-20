class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        hash_map = {}
        for i in range(len(numbers)):
            if target - numbers[i] in hash_map:
                return [hash_map[target - numbers[i]], i+1]
            hash_map[numbers[i]] = i+1
        