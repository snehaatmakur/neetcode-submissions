# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head1 = l1
        head2 = l2
        num1 = 0
        num2 = 0

        place = 1
        while head1:
            num1 += head1.val * place
            place *= 10
            head1 = head1.next

        place = 1
        while head2:
            num2 += head2.val * place
            place *= 10
            head2 = head2.next
        
        sum_ll = num1 + num2

        if sum_ll == 0:
            return ListNode(0)

        ll = ListNode()
        dummy = ll

        while sum_ll:
            dummy.next = ListNode(sum_ll % 10)
            sum_ll = sum_ll // 10
            dummy = dummy.next
        
        return ll.next
