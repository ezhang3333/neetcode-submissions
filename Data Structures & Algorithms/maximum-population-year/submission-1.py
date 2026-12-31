class Solution:
    def maximumPopulation(self, logs: List[List[int]]) -> int:
        population = [0] * 101

        for birth, death in logs:
            population[birth - 1950] += 1
            population[death - 1950] -= 1

        maxPop = 0
        currCount = 0
        index = 0
        for i, change in enumerate(population):
            currCount += change
            if currCount > maxPop:
                maxPop = currCount
                index = i

        return index + 1950