class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return

        # Find left-middle
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Separate the second half
        second = slow.next
        slow.next = None

        # Reverse second half
        prev = None
        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp

        # Merge
        second = prev

        while second:
            tempHead = head.next
            tempSecond = second.next

            head.next = second
            second.next = tempHead

            head = tempHead
            second = tempSecond