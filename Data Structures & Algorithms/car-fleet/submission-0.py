class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        positionAndSpeed = [[pos, spd] for pos, spd in zip(position,speed)]
        positionAndSpeed.sort(reverse=True)

        fleetTimes = []

        for pos, spd in positionAndSpeed:
            hoursToReachDest = (target - pos) / spd
            fleetTimes.append(hoursToReachDest)

            if len(fleetTimes) > 1 and fleetTimes[-1] <= fleetTimes[-2]:
                fleetTimes.pop()

        return len(fleetTimes)
