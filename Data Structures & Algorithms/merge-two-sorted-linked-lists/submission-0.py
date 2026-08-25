# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        l1 = list1
        l2 = list2
        current = ListNode()
        head = current

        while l1 or l2:
            val1 = l1.val if l1 else float('inf')
            val2 = l2.val if l2 else float('inf')
            if val1 < val2:
                current.next = l1
                l1 = l1.next if l1.next else None
            else:
                current.next = l2         
                l2 = l2.next if l2.next else None            

            if l1 or l2:
                current = current.next

        return head.next