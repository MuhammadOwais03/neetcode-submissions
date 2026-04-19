# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        ll1 = list1
        ll2 = list2

        res = ListNode()
        dummy = res

        while ll1 or ll2:
            if  ll1 is None:
                new_node = ListNode(ll2.val)
                if dummy is None:
                    dummy = new_node
                else: 
                    dummy.next = new_node
                dummy = dummy.next
                ll2 = ll2.next
            elif not ll2:
                new_node = ListNode(ll1.val)
                if not dummy:
                    dummy = new_node
                else: 
                    dummy.next = new_node
                dummy = dummy.next
                ll1 = ll1.next
            elif ll1.val > ll2.val:
                new_node = ListNode(ll2.val)
                if not dummy:
                    dummy = new_node
                else:
                    dummy.next = new_node
                    
                dummy = dummy.next
                ll2 = ll2.next
            elif ll1.val < ll2.val:
                new_node = ListNode(ll1.val)
                
                if not dummy:
                    dummy = new_node
                else:
                    dummy.next = new_node
                    
                dummy = dummy.next
                ll1 = ll1.next
            
            elif ll1.val == ll2.val:
                new_node1 = ListNode(ll1.val)
                new_node2 = ListNode(ll2.val)
                
                if not dummy:
                    dummy = new_node1
                else:
                    dummy.next = new_node1
                    dummy = dummy.next
                
                dummy.next = new_node2   
                dummy = dummy.next
                ll2 = ll2.next
                ll1 = ll1.next
        return res.next
        
            