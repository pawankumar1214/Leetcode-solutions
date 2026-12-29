class Solution:
    def countPoints(self, rings: str) -> int:
        rods = [0] * 10

        for i in range(0, len(rings), 2):
            color = rings[i]
            rod = int(rings[i + 1])

            if color == 'R':
                rods[rod] |= 1
            elif color == 'G':
                rods[rod] |= 2
            else:
                rods[rod] |= 4
        
        return sum(1 for r in rods if r == 7)