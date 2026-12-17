#Create a linked list basic functions like insert, delete, display, search, reverse, etc.

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    #print the linked list and count the size of the linked list
    def print_linked_list(self):
        current = self.head
        counter = 0
        while current is not None:
            print(current.data)
            counter += 1
            current = current.next

    #add element at the first position
    def add_first(self, element):
        new_node = Node(element)
        new_node.next = self.head
        self.head = new_node

    #remove from first and return the data removed
    def remove_first(self):
        if self.head is None:
            return None
        data_removed = self.head.data
        self.head = self.head.next
        return data_removed

    def add_last(self, element):
        if self.head is None:
            self.add_first(element)

        else:    
            new_node = Node(element)
            current = self.head

            while current.next is not None:
                current = current.next
            current.next = new_node

    def remove_last(self):

        if self.head is None:
            return None

        current = self.head
        if current.next is None:
            data = current.data
            self.head = None
            return data

        else:
            while current.next.next is not None:
                current = current.next

            data = current.next.data
            current.next = None

            return data


ll1 = LinkedList()

ll1.add_first(10)
ll1.add_first(20)
ll1.add_first(30)
ll1.print_linked_list()

        






