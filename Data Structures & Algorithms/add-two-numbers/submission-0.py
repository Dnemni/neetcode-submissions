# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        r = 0
        new = ListNode()
        currNew = new
        while l1 or l2 or r:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            currNew.next = ListNode((r + v1 + v2) % 10)
            r = (r + v1 + v2) // 10

            currNew = currNew.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        
        return new.next

