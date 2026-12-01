class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        count = 0

        for i in range(len(s)-2):

            first = s[i]
            second = s[i+1]
            third = s[i+2]

            if first != second and first != third and second != third:
                count += 1
        
        return count