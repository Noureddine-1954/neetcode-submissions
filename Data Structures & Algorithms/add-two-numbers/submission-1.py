class Solution:
    def addTwoNumbers(self, l1, l2):
        res_head = ListNode()
        result = res_head

        carry = 0

        while l1 or l2:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0

            total = v1 + v2 + carry

            digit = total % 10
            carry = total // 10

            result.next = ListNode(digit)

            result = result.next

            if l1:
                l1 = l1.next

            if l2:
                l2 = l2.next

        if carry:
            result.next = ListNode(carry)

        return res_head.next