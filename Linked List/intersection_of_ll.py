#problem no 160 intersection of linked list

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def size(self, temp):
        counter = 0
        while temp is not None:
            temp = temp.next
            counter += 1
        return counter

    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        sizeA = self.size(headA)
        sizeB = self.size(headB)

        if sizeA > sizeB:
            difference = sizeA - sizeB
            while difference > 0:
                difference -= 1
                headA = headA.next

        else:
            difference = sizeB - sizeA
            while difference > 0:
                difference -= 1
                headB = headB.next

        while headA != headB :
            headA = headA.next
            headB = headB.next

        return headA
        