"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        h_map = {None: None}
        curr = head
        while curr:
            copy = Node(curr.val)
            h_map[curr] = copy
            curr = curr.next

        curr = head
        while curr:
            copy = h_map[curr]
            copy.next = h_map[curr.next]
            copy.random = h_map[curr.random]
            curr = curr.next

        return h_map[head]