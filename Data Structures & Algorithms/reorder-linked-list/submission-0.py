# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        data = []
        node = head 

        while node:
            data.append(node)
            node = node.next
        
        l, r = 0, len(data) - 1
        while l < r:
            data[l].next = data[r]
            l += 1

            if l == r:
                break

            data[r].next = data[l]
            r -= 1

        data[l].next = None
