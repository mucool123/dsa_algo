#problem no 206 reverse a linked list

class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        current = head
        previous = None

        while current is not None:
            forward = current.next
            current.next = previous
            previous = current
            current = forward

        return previous