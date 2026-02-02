# Cormen Implementation

class Node:
    __slots__ = ("value", "next")
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def insert(self, value):
        node = Node(value)

        if not self.head:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def prepend(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node
        if self.tail is None:
            self.tail = node

    def remove(self, value):
        if not self.head:
            return False

        if self.head and self.head.value == value:
            self.head = self.head.next
            if self.head is self.tail:
                self.tail = self.head
            return True

        prev = self.head
        curr = self.head.next

        while curr is not None:
            if curr.value == value:
                if curr is self.tail:
                    self.tail = prev
                prev.next = curr.next
                curr.next = None
                return True
            else:
                prev = curr
                curr = curr.next

        return False

    def to_list(self):
        return [x for x in self]

    def __iter__(self):
        curr = self.head
        while curr is not None:
            next_node = curr.next
            yield curr.value
            curr = next_node

    def __repr__(self):
        return " -> ".join(str(x) for x in self)

    def __len__(self):
        return self._size