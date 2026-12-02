class Solution:
    def getLucky(self, s: str, k: int) -> int:
        total = 0

        for char in s:
            value = ord(char) - ord('a') + 1
            total += value // 10 + value % 10
        
        for _ in range(k - 1):
            digit_sum = 0
            while total > 0:
                digit_sum += total % 10
                total //= 10
            total = digit_sum
        
        return total