# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        data = []
        size = 0

        for ll in lists:
            while ll:
                data.append(ll.val)
                ll = ll.next
                size += 1
        if not data:
            return None
        data.sort()

        new_ll = ListNode()
        node = new_ll
        idx = 1

        for d in data:
            node.val = d
            if idx != size:
                node.next = ListNode()
            idx += 1
            node = node.next
        
        return new_ll
