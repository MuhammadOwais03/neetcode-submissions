# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        

       

        if not head.next:
                head = None
                return head
            

        prev = None
        curr = head

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        head = prev

        i = 1

        node = head
        prev_node = None
        while i != n:
            prev_node = node
            node = node.next
            i += 1

        if n > 1 and  i == n:
            prev_node.next = node.next
            node.next = None
        else:
            prev_node = node.next
            head = prev_node
        

        prev = None
        curr = head

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        

        return prev
