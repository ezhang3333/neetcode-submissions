class DynamicArray:
    
    def __init__(self, capacity: int):
        self.array = [0] * capacity
        self.end = 0
        self.capacity = capacity

    def get(self, i: int) -> int:
        return self.array[i]

    def set(self, i: int, n: int) -> None:
        self.array[i] = n

    def pushback(self, n: int) -> None:
        if self.end == self.capacity:
            self.resize()
        
        self.array[self.end] = n
        self.end += 1

    def popback(self) -> int:
        self.end -= 1
        return self.array[self.end]

    def resize(self) -> None:
        secondHalf = [0] * self.capacity
        self.array += secondHalf
        self.capacity *= 2

    def getSize(self) -> int:
        return self.end
    
    def getCapacity(self) -> int:
        return self.capacity