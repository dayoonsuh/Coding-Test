class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        n = len(strs)
        # ""
        shortest = 200
        for i in range(n):
            if len(strs[i]) < shortest:
                shortest = len(strs[i])

        if shortest == 0:
            return ""
        print(shortest)
        index = 0

        for index in range(shortest):
            current_letter = strs[0][index]

            for j in range(1, n):
                if strs[j][index] != current_letter:
                    if index == 0:
                        return ""
                    else:
                        return strs[j][:index]
                    
            index += 1
        
        return strs[0][:index]