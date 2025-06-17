class Solution:
    def isPalindrome(self, x: int) -> bool:

        x = str(x)
        st = 0
        end = len(x) - 1

        while st < end :
            if x[st] != x[end]:
                return False
            st += 1
            end -= 1

        return True
