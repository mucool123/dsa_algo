#problem link: https://practice.geeksforgeeks.org/problems/length-of-loop/1



''' Structure of Linked List Node
class Node:
    def __init__(self, data): 
        self.data = data
        self.next = None
'''
class Solution:
    def lengthOfLoop(self, head):
        #code here
        fast = slow = head
        t1 = head
        counter = 1
        
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            
            if slow == fast:
                t2 = slow
                
                while t1!=t2:
                    t1 = t1.next
                    t2 = t2.next
                    
                t1 = t1.next
                
                while t1 != t2:
                    t1 = t1.next
                    counter += 1
                    
                return counter
                
        return 0