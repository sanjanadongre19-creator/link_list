# Create Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Create LinkedList class
class LinkedList:
    def __init__(self):
        self.head = None

    # Insert node at end
    def insert_end(self, data):
        new_node = Node(data)

        # If head is null
        if self.head is None:
            self.head = new_node
            return

        # Move till last node
        current = self.head
        while current.next:
            current = current.next

        # Set last node next to new node
        current.next = new_node

    # Display linked list
    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")


# Driver code
ll = LinkedList()

ll.insert_end(10)
ll.insert_end(20)
ll.insert_end(30)

ll.display()
