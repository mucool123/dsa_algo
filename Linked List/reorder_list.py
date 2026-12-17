#problem: https://leetcode.com/problems/reorder-list/


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def get_middle_node(self, head):
        slow = fast = head

        while fast.next is not None and fast.next.next is not None:
            fast = fast.next.next
            slow = slow.next

        return slow

    def reverse_ll(self, head):
        current = head
        previous = None
        
        while current is not None:
            forward = current.next
            current.next = previous
            previous = current
            current = forward

        return previous

    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        middle_node = self.get_middle_node(head)
        ll2 = middle_node.next
        middle_node.next = None
        ll2 = self.reverse_ll(ll2)

        ll1 = head
        
        #save forward connection for both as f1 and f2
        while ll1 is not None and ll2 is not None:
            f1 = ll1.next
            f2 = ll2.next

            ll1.next = ll2
            ll2.next = f1

            ll1 = f1
            ll2 = f2

        return ll1

            


        