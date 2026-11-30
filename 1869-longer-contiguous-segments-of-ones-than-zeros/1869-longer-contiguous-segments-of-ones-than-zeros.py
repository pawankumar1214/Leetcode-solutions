class Solution:
    def checkZeroOnes(self, s: str) -> bool:
        
        max_ones = max_zeros = 0
        count = 0
        current_char = s[0]

        for char in s:
            if char == current_char:
                count += 1
            else:
                if current_char == '1':
                    max_ones = max(max_ones, count)
                else:
                    max_zeros = max(max_zeros, count)
                
                current_char = char
                count = 1
        
        if current_char == '1':
            max_ones = max(max_ones, count)
        else:
            max_zeros = max(max_zeros, count)
        
        return max_ones > max_zeros
