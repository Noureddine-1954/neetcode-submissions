# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        new_ll = ListNode()
        data = []
        node = head
        c = 0

        sub = []
        while node:
            sub.append(node.val)
            c += 1
            if c == k:
                data.append(sub[::-1])
                sub = []
                c = 0
            node = node.next
        
        if sub:
            data.append(sub)

        dummy = ListNode(0)
        node = dummy

        for group in data:
            for val in group:
                node.next = ListNode(val)
                node = node.next

        return dummy.next
