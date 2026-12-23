class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def push(self, value):
        node = Node(value)
        node.next = self.top
        self.top = node

    def pop(self):
        value = self.top.value
        self.top = self.top.next
        return value


def main():
    filename = 'input_task1_ex4'
    with open(filename, 'r', encoding='utf-8') as file:
        m = int(file.readline())
        stack = Stack()
        result = []

        for _ in range(m):
            command = file.readline().split()

            if command[0] == '+':
                stack.push(int(command[1]))
            else:
                result.append(str(stack.pop()))

    print('\n'.join(result))


if __name__ == '__main__':
    main()