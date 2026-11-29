"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        copyHead = Node(head.val)
        
        # list ptrs
        curr = head
        copyCurr = copyHead

        # dictionary of random linkages
        oldToCopy = {}

        while curr:
            nextNode = curr.next

            # link copy list
            if nextNode:
                copyNext = Node(nextNode.val)
                copyCurr.next = copyNext

            # insert random link into dic
            oldToCopy[curr] = copyCurr 

            # update ptrs to next nodes
            copyCurr = copyCurr.next
            curr = nextNode
        
        curr = head
        while curr:
            copy = oldToCopy[curr]
            copy.random = oldToCopy[curr.random] if curr.random else None

            curr = curr.next
        
        return copyHead