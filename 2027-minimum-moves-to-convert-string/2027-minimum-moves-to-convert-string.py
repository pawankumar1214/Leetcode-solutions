class Solution:
    def minimumMoves(self, s: str) -> int:
        moves = 0
        i = 0

        while i < len(s):
            if s[i] == 'O':
                i += 1
            else:
                moves += 1
                i += 3
        return moves


# end