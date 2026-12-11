class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class HashTable:
    def __init__(self):
        self.size = 2 ** 20
        self.keys = [None] * self.size
        self.values = [None] * self.size
        self.DELETED = object()

    def _hash(self, key):
        h = 0
        for char in key:
            h = (h * 31 + ord(char)) % self.size
        return h

    def get(self, key):
        idx = self._hash(key)

        while self.keys[idx] is not None:
            if self.keys[idx] == key:
                return self.values[idx]

            idx = (idx + 1) % self.size

        return None

    def put(self, key, node):
        idx = self._hash(key)
        first_deleted = -1

        while self.keys[idx] is not None:
            if self.keys[idx] == key:
                self.values[idx] = node
                return

            if self.keys[idx] is self.DELETED and first_deleted == -1:
                first_deleted = idx

            idx = (idx + 1) % self.size

        if first_deleted != -1:
            idx = first_deleted

        self.keys[idx] = key
        self.values[idx] = node

    def delete(self, key):
        idx = self._hash(key)

        while self.keys[idx] is not None:
            if self.keys[idx] == key:
                self.keys[idx] = self.DELETED
                self.values[idx] = None
                return

            idx = (idx + 1) % self.size


class LinkedMap:
    def __init__(self):
        self.table = HashTable()
        self.head = Node(None, None)
        self.tail = Node(None, None)

        self.head.next = self.tail
        self.tail.prev = self.head

    def put(self, key, value):
        node = self.table.get(key)

        if node is not None:
            node.value = value
            return

        node = Node(key, value)

        last = self.tail.prev
        last.next = node
        node.prev = last
        node.next = self.tail
        self.tail.prev = node

        self.table.put(key, node)

    def delete(self, key):
        node = self.table.get(key)

        if node is None:
            return

        node.prev.next = node.next
        node.next.prev = node.prev

        self.table.delete(key)

    def get(self, key):
        node = self.table.get(key)

        if node is None:
            return '<none>'

        return node.value

    def prev(self, key):
        node = self.table.get(key)

        if node is None or node.prev is self.head:
            return '<none>'

        return node.prev.value

    def next(self, key):
        node = self.table.get(key)

        if node is None or node.next is self.tail:
            return '<none>'

        return node.next.value


def main():
    with open('input_task4_ex2', 'r', encoding='utf-8') as fi:
        n = int(fi.readline())

        linked_map = LinkedMap()
        results = []

        for _ in range(n):
            command = fi.readline().split()

            operation = command[0]
            key = command[1]

            if operation == 'put':
                linked_map.put(key, command[2])
            elif operation == 'delete':
                linked_map.delete(key)
            elif operation == 'get':
                results.append(linked_map.get(key))
            elif operation == 'prev':
                results.append(linked_map.prev(key))
            elif operation == 'next':
                results.append(linked_map.next(key))

    print('\n'.join(results))


if __name__ == '__main__':
    main()