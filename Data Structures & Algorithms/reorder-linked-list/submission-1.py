# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        if not head or not head.next:
            return

        curr = head
        length = 0
        while curr:
            curr = curr.next
            length += 1
        
        mid_len = (length + 1) // 2

        mid = head
        while mid_len > 1:
            mid = mid.next
            mid_len -= 1

        current = mid.next
        prev = mid.next = None

        while current:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt
        
        first, second = head, prev
        while first and second:
            l1, l2 = first.next, second.next
            first.next = second
            second.next = l1
            first, second = l1, l2
        