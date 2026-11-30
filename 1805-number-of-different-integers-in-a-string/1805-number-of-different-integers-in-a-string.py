class Solution:
    def numDifferentIntegers(self, word: str) -> int:
        unique_numbers = set()
        current_number = ""

        for char in word:
            if char.isdigit():
                current_number += char
            else:
                if current_number:
                    unique_numbers.add(int(current_number))
                    current_number = ""
        
        if current_number:
            unique_numbers.add(int(current_number))
        
        return len(unique_numbers)


        