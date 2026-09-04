# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        new_head = None
        node = None
        old_head = head

        while old_head is not None:
            temp = old_head.next
            old_head.next = new_head
            new_head = old_head
            old_head = temp

        return new_head
