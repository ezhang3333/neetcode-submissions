class Solution:
    def tribonacci(self, n: int) -> int:
        if n == 0:
            return 0
        if n == 1 or n == 2:
            return 1
    
        t0, t1, t2 = 0, 1, 1
        
        for i in range(n - 3):
            oldT2 = t2
            oldT1 = t1
            t2 = t0 + t1 + t2
            t1 = oldT2
            t0 = oldT1

        return t0 + t1 + t2