class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        if letters[0] > target or letters[-1] < target:
            return letters[0]
        
        left, right = 0, len(letters) - 1
        last = 0
        while left <= right:
            mid = (left + right)//2
            print(left, right, mid)

            if letters[mid] < target:
                left = mid + 1
            elif letters[mid] > target:
                last = mid
                right = mid - 1
            else:
                left = mid + 1
            
        return letters[last]
                

        
