class CountSquares:

    def __init__(self):
        self.pointToCount = {}
        self.points = []

    def add(self, point: List[int]) -> None:
        if (point[0], point[1]) in self.pointToCount:
            self.pointToCount[(point[0], point[1])] += 1
        else:
            self.pointToCount[(point[0], point[1])] = 1
            self.points.append((point[0], point[1]))

    def count(self, point: List[int]) -> int:
        x, y = point[0], point[1]
        
        count = 0
        for testX, testY in self.points:
            if testX == x and y != testY:
                dist = abs(y - testY)

                if (x - dist, y) in self.pointToCount and (testX - dist, testY) in self.pointToCount:
                    count += self.pointToCount[(testX, testY)] * self.pointToCount[(testX - dist, testY)] * self.pointToCount[(x - dist, y)]

                if (x + dist, y) in self.pointToCount and (testX + dist, testY) in self.pointToCount:
                    count += self.pointToCount[(testX, testY)] * self.pointToCount[(testX + dist, testY)] * self.pointToCount[(x + dist, y)]

        return count