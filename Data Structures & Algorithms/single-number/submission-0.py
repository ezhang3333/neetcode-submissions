class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        distinctNumbers = set()

        for num in nums:
            if num in distinctNumbers:
                distinctNumbers.remove(num)
            else:
                distinctNumbers.add(num)

        return distinctNumbers.pop()