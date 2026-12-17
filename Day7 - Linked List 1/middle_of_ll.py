#problem no 876 middle of linked list

class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        fast = slow = head

        while fast is not None and fast.next is not None:
            fast = fast.next.next
            slow = slow.next

        return slow