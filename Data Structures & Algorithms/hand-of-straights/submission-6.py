class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        handLen = len(hand)
        if handLen % groupSize != 0:
            return False
        
        valCount = {}
        minVal = hand[0]

        for val in hand:
            minVal = min(minVal, val)
            if val in valCount:
                valCount[val] += 1
            else:
                valCount[val] = 1
        
        for start in sorted(valCount):
            while valCount[start] > 0:
                for currMin in range(start, start + groupSize):
                    if currMin not in valCount or valCount[currMin] == 0:
                        return False
                    else:
                        valCount[currMin] -= 1

        return True