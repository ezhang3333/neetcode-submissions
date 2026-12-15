class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        currentChange = {5 : 0, 10: 0, 20: 0}
        # the change can either be:
        # 5 -> nothing
        # 10 -> 5
        # 20 -> (5, 5, 5) or (10, 5)

        for bill in bills:
            currentChange[bill] += 1
            if bill == 5:
                continue
            elif bill == 10:
                if currentChange[5] == 0:
                    return False
                else:
                    currentChange[5] -= 1
                    continue
            else:
                if currentChange[10] >=1 and currentChange[5] >= 1:
                    currentChange[10] -= 1
                    currentChange[5] -=1 
                    continue
                elif currentChange[5] >= 3:
                    currentChange[5] -= 3
                    continue
                else:
                    return False
        
        return True