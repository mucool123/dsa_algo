#problem no 234 palindrome linked list

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:

    def reverse_ll(self, head):
        current = head
        previous = None
        
        while current is not None:
            forward = current.next
            current.next = previous
            previous = current
            current = forward

        return previous

    def get_middle_node(self, head):
        fast = slow = head

        while fast.next is not None and fast.next.next is not None:
            fast = fast.next.next
            slow = slow.next

        return slow


    def isPalindrome(self, head: ListNode | None) -> bool:

        if head is None or head.next is None:
            return True

        else:   
            #get the middle node and subsequent nodes, get the head2 of second ll to seperate them by making mid.next as None
            mid_ll = self.get_middle_node(head)
            h2 = mid_ll.next
            mid_ll.next = None

            h2 = self.reverse_ll(h2)
            h1 = head

            while h1 is not None and h2 is not None:
                if h1.val != h2.val:
                    return False
                else:
                    h1 = h1.next
                    h2 = h2.next

            return True


        


        