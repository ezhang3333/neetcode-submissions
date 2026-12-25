class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        deadset = set(deadends)
        
        if "0000" in deadset:
            return -1
        
        queue = deque([("0000", 0)])
        visited = set()

        while queue:
            comb, count = queue.popleft()

            if comb == target:
                return count
            
            for i in range(4):
                charVal = int(comb[i])
                plusVal = (charVal + 1) % 10
                minusVal = (charVal - 1) % 10

                plusComb = comb[:i] + str(plusVal) + comb[i + 1:]
                minusComb = comb[:i] + str(minusVal) + comb[i + 1:]

                for neighbor in [plusComb, minusComb]:
                    if neighbor not in visited and neighbor not in deadset:
                        visited.add(neighbor)
                        queue.append((neighbor, count + 1))

        return -1