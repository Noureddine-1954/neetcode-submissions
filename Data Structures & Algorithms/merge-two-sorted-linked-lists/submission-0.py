# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        new_head = ListNode()
        new_node = new_head
        f_head = list1
        s_head = list2

        while f_head and s_head:
            val_1, val_2 = f_head.val, s_head.val
            if val_1 < val_2:
                new_node.next = ListNode(val=val_1)
                f_head = f_head.next
            else:
                new_node.next = ListNode(val=val_2)
                s_head = s_head.next
            new_node = new_node.next
        while f_head:
            new_node.next = ListNode(f_head.val)
            f_head = f_head.next
            new_node = new_node.next
        while s_head:
            new_node.next = ListNode(s_head.val)
            s_head = s_head.next
            new_node = new_node.next
        
        return new_head.next