class Solution:
    def secondHighest(self, s: str) -> int:
        first_largest = -1
        second_largest = -1

        for char in s:
            if char.isdigit():
                digit = int(char)
                if digit > first_largest:
                    second_largest = first_largest
                    first_largest = digit
                elif digit > second_largest and digit != first_largest:
                    second_largest = digit
        
        return second_largest