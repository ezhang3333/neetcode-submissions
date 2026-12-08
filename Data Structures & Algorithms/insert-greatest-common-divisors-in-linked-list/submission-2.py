# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return None

        def gcd(numA, numB):
            while numA % numB != 0:
                numA, numB = numB, numA % numB
            return numB

        curr = head

        while curr.next:
            nodeVal = gcd(curr.val, curr.next.val)
            
            temp = curr.next
            curr.next = ListNode(nodeVal, temp)

            curr = temp
        

        return head