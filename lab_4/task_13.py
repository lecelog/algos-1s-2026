
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


def display_nodes(start):
    current = start
    while current:
        print(current.data, end=' ')
        current = current.next
    print()


def search_node(start, key):
    current = start
    while current:
        if current.data == key:
            return current
        current = current.next
    return None


class Stack:
    def __init__(self):
        self.top = None

    def isEmpty(self):
        return self.top is None

    def push(self, data):
        node = Node(data)
        node.next = self.top
        self.top = node

    def pop(self):
        if self.isEmpty():
            raise IndexError('Стек пуст')
        data = self.top.data
        self.top = self.top.next
        return data

    def display(self):
        display_nodes(self.top)


class Queue:
    def __init__(self, max_size=None):
        self.front = None
        self.back = None
        self.size = 0
        self.max_size = max_size

    def isEmpty(self):
        return self.front is None

    def Enqueue(self, data):
        if self.max_size is not None and self.size >= self.max_size:
            raise OverflowError('Очередь переполнена')
        node = Node(data)
        if self.isEmpty():
            self.front = node
        else:
            self.back.next = node

        self.back = node
        self.size += 1

    def Dequeue(self):
        if self.isEmpty():
            raise IndexError('Очередь пуста')
        data = self.front.data
        self.front = self.front.next
        self.size -= 1
        if self.front is None:
            self.back = None
        return data

    def display(self):
        display_nodes(self.front)


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def display(self):
        display_nodes(self.head)

    def add_beginning(self, data):
        node = Node(data)
        node.next = self.head
        self.head = node

    def delete_beginning(self):
        if self.head is None:
            raise IndexError('Список пуст')
        data = self.head.data
        self.head = self.head.next
        return data

    def search(self, key):
        return search_node(self.head, key)

    def add_after(self, key, data):
        current = self.search(key)
        if current is None:
            return False
        node = Node(data)
        node.next = current.next
        current.next = node
        return True

    def delete_after(self, key):
        current = self.search(key)
        if current is None or current.next is None:
            return None
        data = current.next.data
        current.next = current.next.next
        return data


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def display(self):
        display_nodes(self.head)

    def add_beginning(self, data):
        node = Node(data)
        node.next = self.head
        if self.head is None:
            self.tail = node
        else:
            self.head.prev = node

        self.head = node

    def delete_beginning(self):
        if self.head is None:
            raise IndexError('Список пуст')
        data = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        else:
            self.head.prev = None

        return data

    def add_end(self, data):
        node = Node(data)
        node.prev = self.tail
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node

    def delete_end(self):
        if self.tail is None:
            raise IndexError('Список пуст')
        data = self.tail.data
        self.tail = self.tail.prev
        if self.tail is None:
            self.head = None
        else:
            self.tail.next = None
        return data

    def search(self, key):
        return search_node(self.head, key)

    def add_before(self, key, data):
        current = self.search(key)
        if current is None:
            return False
        node = Node(data)
        node.next = current
        node.prev = current.prev
        if current.prev is None:
            self.head = node
        else:
            current.prev.next = node
        current.prev = node
        return True

    def delete_before(self, key):
        current = self.search(key)
        if current is None or current.prev is None:
            return None
        node = current.prev
        data = node.data
        if node.prev is None:
            self.head = current
        else:
            node.prev.next = current
        current.prev = node.prev
        return data


def main():
    print('СТЕК')
    stack = Stack()
    print('Пустой:', stack.isEmpty())

    stack.push(10)
    stack.push(20)
    stack.push(30)
    stack.display()

    print('Извлечён:', stack.pop())
    stack.display()
    print('Пустой:', stack.isEmpty())

    print('\nОЧЕРЕДЬ')
    queue = Queue(max_size=3)
    queue.Enqueue(10)
    queue.Enqueue(20)
    queue.Enqueue(30)
    queue.display()

    print('Извлечён:', queue.Dequeue())
    queue.Enqueue(40)
    queue.display()

    print('\nОДНОСВЯЗНЫЙ СПИСОК')
    singly = SinglyLinkedList()
    singly.add_beginning(20)
    singly.add_beginning(10)
    singly.add_after(20, 30)
    singly.display()

    print('Найден:', singly.search(20).data)
    print('Удалён:', singly.delete_after(20))
    singly.display()
    print('Поиск отсутствующего:', singly.search(100))

    print('\nДВУСВЯЗНЫЙ СПИСОК')
    doubly = DoublyLinkedList()
    doubly.add_beginning(20)
    doubly.add_beginning(10)
    doubly.add_end(40)
    doubly.add_before(40, 30)
    doubly.display()

    print('Найден:', doubly.search(30).data)
    print('Удалён:', doubly.delete_before(40))
    doubly.display()

    print('Удалён с начала:', doubly.delete_beginning())
    print('Удалён с конца:', doubly.delete_end())
    doubly.display()


if __name__ == '__main__':
    main()