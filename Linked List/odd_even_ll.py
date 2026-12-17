#problem no 328 odd even linked list



# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        #odd head, even tail
        oh = ot = ListNode(-1)
        eh = et = ListNode(-1)
        idx = 1
        temp = head

        while temp is not None:
            if idx % 2 != 0:
                ot.next = temp
                ot = ot.next
            else:
                et.next = temp
                et = et.next

            temp = temp.next
            idx += 1
        
        et.next = None
        ot.next = eh.next

        return oh.next




        




        