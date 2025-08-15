class Solution:
    def myAtoi(self, s: str) -> int:
        
        s = s.strip()
        l = len(s)

        if l == 0:
            return 0
        
        negative = False

        if s[0] == '-':
            negative =True
            digit = 1
        elif s[0] == '+':
            digit = 1
        
        elif s[0].isnumeric():
            digit = 0

        else:
            return 0
        
        firstdigit = digit
        while digit < l:
            
            if not s[digit].isnumeric():
                break
            else:
                digit += 1
        
        number = s[firstdigit:digit]

        if len(number)>0:
            number = int(number)
        else:
            return 0

        MAX_INT = (2**31)-1
        MIN_INT = -(2**31)
        
        if number > MAX_INT:
            if negative:
                return MIN_INT
            else:
                return MAX_INT

        if negative:
            return -number
        else:
            return number