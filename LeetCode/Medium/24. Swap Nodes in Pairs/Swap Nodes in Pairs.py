# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        if not head or head.next == None:
            return head
        
        temp_node = ListNode(0, head)
        prev = temp_node
        
        while prev.next and prev.next.next:
            first = prev.next
            second = first.next
        
            first.next = second.next
            second.next = first
            prev.next = second

            prev=first

        return temp_node.next



        return head