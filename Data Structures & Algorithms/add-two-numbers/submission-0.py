# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        current = dummy
        carry = 0

        while l1 or l2 or carry != 0:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0
            add = val1 + val2 + carry
            carry, add = divmod(add, 10)

            current.next = ListNode(add)
            current = current.next

            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        
        return dummy.next

        