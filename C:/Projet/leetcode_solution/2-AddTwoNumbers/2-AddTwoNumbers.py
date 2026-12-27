# Last updated: 27/12/2026 11:19:30
# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = 


class Solution(object):
    def addTwoNumbers(self, l1, l2):

        n1 = 0
        n2 = 0

        idx = 0
        while l1:
            n1 += l1.val * 10**idx
            l1 = l1.next
            idx += 1

        idx = 0
        while l2:
            n2 += l2.val * 10**idx
            l2 = l2.next
            idx += 1

        n3 = n1 + n2

        dummy = ListNode(0)
        current = dummy

        while n3 > 0:
            rest = n3 % 10
            current.next = ListNode(rest)
            current = current.next
            n3 //= 10

        if dummy.next is None:
            return ListNode(0)

        return dummy.next