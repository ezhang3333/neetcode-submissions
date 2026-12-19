from collections import deque

class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        rQ = deque()
        dQ = deque()

        for i, party in enumerate(senate):
            if party == "R":
                rQ.append(i)
            else:
                dQ.append(i)
        
        LEN = len(senate)
        while rQ and dQ:
            if rQ[0] > dQ[0]:
                rQ.popleft()
                idx = dQ.popleft()
                dQ.append(idx + LEN)
            else:
                dQ.popleft()
                idx = rQ.popleft()
                rQ.append(idx + LEN)

        return "Radiant" if rQ else "Dire"