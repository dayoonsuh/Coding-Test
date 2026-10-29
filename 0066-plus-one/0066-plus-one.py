class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        if digits[-1] != 9:
            digits[-1] +=1
            return digits
        else:
            digits = int(''.join(map(str, digits))) + 1
            return [int(i) for i in str(digits)]

        