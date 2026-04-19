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
        
        if not head:
            return None  # Edge case: empty list

        res = {}  # Maps old nodes to new nodes

        # Step 1: Create all new nodes without links
        node = head
        while node:
            res[node] = Node(node.val)  # Create a new node copy
            node = node.next

        # Step 2: Assign next and random pointers
        node = head
        while node:
            res[node].next = res.get(node.next)  # Set next pointer
            res[node].random = res.get(node.random)  # Set random pointer
            node = node.next

        return res[head]  # Return the head of the copied list
