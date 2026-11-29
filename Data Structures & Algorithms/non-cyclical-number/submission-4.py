class Solution:
    def isHappy(self, n: int) -> bool:
        seenNums = set()
        curr = n
 
        while curr != 1:
            if curr in seenNums:
                return False
            
            seenNums.add(curr)
            
            calc = 0
            while curr > 0:
                calc += (curr % 10) ** 2
                curr = curr // 10
            
            curr = calc

        return True