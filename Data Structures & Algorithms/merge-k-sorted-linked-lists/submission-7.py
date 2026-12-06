# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Where N is number of lists and M is the average length of linked list
# Runtime is (M log N)
class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None

        # O(m + n) m is length of first and n is length of second
        def mergeTwoLists(headOne, headTwo):
            # assume inputs are not null
            dummy = ListNode()
            tail = dummy
            one, two = headOne, headTwo

            while one and two:
                if one.val <= two.val:
                    tail.next = one
                    one = one.next
                else:
                    tail.next = two
                    two = two.next
                tail = tail.next
            
            if one:
                tail.next = one
            elif two:
                tail.next = two
            
            return dummy.next

        # O(log numLists * (m + n))
        def dp(left, right):
            if right == left:
                return lists[right]

            mid = (right + left) // 2
            mid += 1

            leftList = dp(left, mid - 1)
            rightList = dp(mid, right)

            return mergeTwoLists(leftList, rightList)
        
        return dp(0, len(lists) - 1)

# [1, 2, 4] , [1, 3, 5], [3, 6]

# dp(0, 2)
# mid = 1
# leftHalf = [1,2,4]
# rightHalf = [1,3,5], [3,6]

# leftList = dp(0, 0)
# rightList = dp(1, 2)


