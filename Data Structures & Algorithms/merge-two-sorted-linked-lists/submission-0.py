# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        listOneCurr = list1
        listTwoCurr = list2

        dummy = ListNode()
        tail = dummy

        while listOneCurr and listTwoCurr:
            if listOneCurr.val <= listTwoCurr.val:
                tail.next = listOneCurr
                listOneCurr = listOneCurr.next
            else:
                tail.next = listTwoCurr
                listTwoCurr = listTwoCurr.next
            
            tail = tail.next
        
        if listOneCurr:
            tail.next = listOneCurr
        else:
            tail.next = listTwoCurr
        
        return dummy.next