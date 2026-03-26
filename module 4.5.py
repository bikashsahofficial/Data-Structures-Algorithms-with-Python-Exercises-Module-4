class ListNode():
    def __init__(self, data=None, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev

    def __repr__(self):
        return f'<ListNode: { self.data } >'

class DoublyLinkedList():
    def __init__(self):
        self.head = self.tail = None
        self.size = 0

    def __repr__(self):
        current_node = self.head
        values = ''
        while current_node:
            values += f', {current_node.data}'
            current_node = current_node.next
        plural = '' if self.size == 1 else 's'
        return f'<DoublyLinkedList ({self.size} element{plural}): [{values.lstrip(", ")}]>'

    def append(self, value):
        new_node = ListNode(value, next=None, prev=self.tail)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def remove(self, index):
        # 1. Check if index is within bounds
        if index < 0 or index >= self.size:
            raise ValueError('Index out of bounds')

        # 2. Locate the node to be removed
        # In a doubly linked list, we can choose to start from head or tail,
        # but starting from head is the standard for this exercise.
        current_node = self.head
        for _ in range(index):
            current_node = current_node.next

        value = current_node.data
        previous_node = current_node.prev
        next_node = current_node.next

        # 3. Update the 'next' pointer of the node BEFORE current_node
        if previous_node is None:
            # We are removing the head
            self.head = next_node
        else:
            previous_node.next = next_node

        # 4. Update the 'prev' pointer of the node AFTER current_node
        if next_node is None:
            # We are removing the tail
            self.tail = previous_node
        else:
            next_node.prev = previous_node

        # 5. Update size and return the removed value
        self.size -= 1
        return value