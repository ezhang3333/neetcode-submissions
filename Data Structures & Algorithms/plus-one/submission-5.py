class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        idx = len(digits) - 1
        if digits[idx] != 9:
            digits[idx] += 1
            return digits

        while digits[idx] == 9 and idx >= 0:
            digits[idx] = 0
            idx -= 1
        
        if idx == -1:
            return [1] + digits
        else:
            digits[idx] += 1
            return digits