# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return

        # 1. Put all node references into a list
        nodes = []
        curr = head
        while curr:
            nodes.append(curr)
            curr = curr.next

        # 2. Classic two pointers converging from both ends
        left, right = 0, len(nodes) - 1
        while left < right:
            nodes[left].next = nodes[right]
            left += 1
            if left == right:  # Prevents self-loop on even-length lists
                break
            nodes[right].next = nodes[left]
            right -= 1

        # 3. Terminate the new tail so there's no cycle
        nodes[left].next = None
