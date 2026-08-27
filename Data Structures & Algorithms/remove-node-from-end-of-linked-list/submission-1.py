# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        current = head
        dum = ListNode(0, head)
        prev = dum
        i = 1

        while n > 0:
            current = current.next
            n -= 1
        
        while current:
            prev = prev.next
            current = current.next

        prev.next = prev.next.next

        return dum.next    

        
        