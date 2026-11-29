class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {} # key : node
        self.capacity = capacity

        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]

            # remove node from its current position
            node.prev.next = node.next
            node.next.prev = node.prev

            # insert into the head
            prevHead = self.head.next
            node.prev = self.head
            prevHead.prev = node
            node.next = prevHead
            self.head.next = node
            
            return node.value
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].value = value
            self.get(key)
            return
        else:     
            if len(self.cache) == self.capacity:
                lastNode = self.tail.prev

                lastNode.prev.next = self.tail
                self.tail.prev = lastNode.prev
                del self.cache[lastNode.key]
            
            # create node and add to cache
            node = Node(key, value)
            self.cache[key] = node

            # insert into the head
            prevHead = self.head.next
            node.prev = self.head
            prevHead.prev = node
            node.next = prevHead
            self.head.next = node
            
            return
