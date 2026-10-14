class Solution:
    def isValid(self, s: str) -> bool:
        close = [')', '}', ']']
        if s is None or len(s) % 2 > 0 or s[0] in close:
            return False

        collected = []
        for c in s:
            if c in close:
                if len(collected)==0:
                    return False
                elif c != collected[-1]:
                    return False
                else:
                    collected.pop()
            else:
                if c == '(':
                    collected.append(')')
                elif c == '{':
                    collected.append('}')
                elif c == "[":
                    collected.append(']')
        
        if collected == []:
            return True
        else:
            return False