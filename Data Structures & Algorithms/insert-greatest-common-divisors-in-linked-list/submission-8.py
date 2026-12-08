# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return None

        curr = head

        while curr.next:
            numA, numB = curr.val, curr.next.val
            while numB != 0:
                numA, numB = numB, numA % numB
            
            temp = curr.next
            curr.next = ListNode(numA, temp)

            curr = temp
        

        return head