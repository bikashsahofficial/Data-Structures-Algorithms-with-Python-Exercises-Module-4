class Stack:
    """A stack implemented using a singly linked list."""

    class Node:
        def __init__(self, data):
            self.data = data
            self.next = None

    def __init__(self):
        self.top = None
        self.size = 0

    def push(self, value):
        """Add a new element to the top of the stack."""
        new_node = self.Node(value)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    def pop(self):
        """Remove and return the top element, or None if empty."""
        if self.top is None:
            return None
        data = self.top.data
        self.top = self.top.next
        self.size -= 1
        return data

    def __repr__(self):
        """Return a string representation of the stack."""
        elements = []
        current = self.top
        while current:
            # Use str() to avoid extra quotes around strings
            elements.append(str(current.data))
            current = current.next
        plural = "s" if self.size != 1 else ""
        return f"<Stack ({self.size} element{plural}): [{', '.join(elements)}]>"