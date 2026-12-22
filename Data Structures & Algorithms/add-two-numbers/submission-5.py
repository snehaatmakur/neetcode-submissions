# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # head1 = l1
        # head2 = l2
        # num1 = 0
        # num2 = 0

        # place = 1
        # while head1:
        #     num1 += head1.val * place
        #     place *= 10
        #     head1 = head1.next

        # place = 1
        # while head2:
        #     num2 += head2.val * place
        #     place *= 10
        #     head2 = head2.next
        
        # sum_ll = num1 + num2

        # if sum_ll == 0:
        #     return ListNode(0)

        # ll = ListNode()
        # dummy = ll

        # while sum_ll:
        #     dummy.next = ListNode(sum_ll % 10)
        #     sum_ll = sum_ll // 10
        #     dummy = dummy.next
        
        # return ll.next
        
        head1 = l1
        head2 = l2
        
        ll = ListNode()
        dummy = ll
        
        remainder = 0
        
        while head1 or head2 or remainder:
            val1 = head1.val if head1 else 0
            val2 = head2.val if head2 else 0

            sumll = val1 + val2 + remainder
            remainder = sumll // 10
            dummy.next = ListNode(sumll % 10)

            dummy = dummy.next
            if head1:
                head1 = head1.next
            if head2:
                head2 = head2.next
        
        return ll.next
            



