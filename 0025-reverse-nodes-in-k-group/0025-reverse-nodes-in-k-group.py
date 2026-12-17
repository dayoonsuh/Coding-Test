# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        cur = head
        n = 0
        while cur is not None:
            n += 1
            cur = cur.next
        cnt1 = n // k
        # print(head)

        dummy = ListNode(0, head)
        
        prev_tail = dummy
        cur = dummy.next
        for i in range(cnt1):
            tail = cur
            prev = None
            for j in range(k):
                next_node = cur.next
                cur.next = prev
                prev = cur
                cur = next_node
            tail.next = cur
            prev_tail.next = prev
            prev_tail = tail

        return dummy.next

