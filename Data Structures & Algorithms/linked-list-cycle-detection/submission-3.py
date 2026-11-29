# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head is None or head.next is None or head.next.next is None:
            return False

        slow, fast = head, head.next.next

        while fast is not None:
            if (slow == fast):
                return True
            elif fast.next is None:
                return False
            elif fast.next.next is None:
                return False
            else:
                slow = slow.next
                fast = fast.next.next

        return False        
