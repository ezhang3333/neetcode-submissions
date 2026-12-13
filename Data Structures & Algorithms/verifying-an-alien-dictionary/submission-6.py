class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        charVal = {}
        for i in range(len(order)):
            charVal[order[i]] = i

        for j in range(len(words) - 1):
            first, second = words[j], words[j + 1]
            one, two = 0, 0

            while one < len(first) and two < len(second) and first[one] == second[two]:
                one += 1
                two += 1
            if one < len(first) and two == len(second):
                return False
            if one < len(first) and two < len(second) and charVal[first[one]] > charVal[second[two]]:
                return False

        return True