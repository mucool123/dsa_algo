#problem no 21 merge two sorted linked list

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


#DH/DT stands for Dummy head and Dummy tail

class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        head = tail = ListNode(-1)

        while list1 is not None and list2 is not None:
            if list1.val > list2.val:
                tail.next = list2
                list2 = list2.next
            else:
                tail.next = list1
                list1 = list1.next

            tail = tail.next

        if list1 is not None:
            tail.next = list1
        else:
            tail.next = list2

        return head.next