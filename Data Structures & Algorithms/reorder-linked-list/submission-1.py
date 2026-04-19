# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        if head.next is None:
            return

        #Middle point
        slow = head
        fast = head
        while fast and fast.next:
            prev = slow  
            slow = slow.next
            fast = fast.next.next
        prev.next = None  
        
        #Reversed the linked list
        curr = slow
        prev = None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        #alternate merge
        ptr1 = head
        ptr2 = prev

        dummy = ListNode()
        res = dummy  

        while ptr1 and ptr2:
            dummy.next = ptr1  
            ptr1 = ptr1.next   
            dummy = dummy.next 

            dummy.next = ptr2  
            ptr2 = ptr2.next   
            dummy = dummy.next 

        
        dummy.next = ptr1 if ptr1 else ptr2

        head = res
        
        
        