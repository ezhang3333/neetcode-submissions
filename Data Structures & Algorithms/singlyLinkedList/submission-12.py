class ListNode:

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
# (3) -> (2) -> (1)
# 3 nodes
class LinkedList:
    
    def __init__(self):
        self.dummyHead = ListNode()
        self.tail = self.dummyHead
        self.len = 0
    
    def get(self, index: int) -> int:
        if index < 0 or self.len <= index:
            return -1
        
        curr = self.dummyHead.next
        for _ in range(index):
            curr = curr.next
        
        return curr.val

    def insertHead(self, val: int) -> None:
        newHead = ListNode(val, self.dummyHead.next)
        self.dummyHead.next = newHead

        if self.len == 0:
            self.tail = newHead

        self.len += 1

    def insertTail(self, val: int) -> None:
        newTail = ListNode(val)
        self.tail.next = newTail
        self.tail = newTail
        self.len += 1

    def remove(self, index: int) -> bool:
        if index < 0 or index >= self.len:
            return False

        curr = self.dummyHead.next
        prev = self.dummyHead

        for _ in range(index):
            prev = curr
            curr = curr.next

        prev.next = curr.next
        if curr == self.tail:
            self.tail = prev

        self.len -= 1
        return True

    def getValues(self) -> List[int]:
        values = []
        curr = self.dummyHead.next

        while curr:
            values.append(curr.val)
            curr = curr.next
        
        return values
