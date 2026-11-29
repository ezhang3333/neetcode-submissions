class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)

        while left < right:
            testPoint = (right + left) // 2

            hoursWithTestPoint = sum(math.ceil(pile / testPoint) for pile in piles)

            if hoursWithTestPoint <= h:
                right = testPoint
            else:
                left = testPoint + 1
            
        return left