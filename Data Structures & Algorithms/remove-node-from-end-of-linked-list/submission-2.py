# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        size = 0
        node = head
        while node:
            node = node.next
            size += 1
        size -= n
        if size == 0:
            return head.next
        node = head
        c = 0
        while node:
            c += 1
            if c == size:
                node.next = node.next.next
            node = node.next
        return head