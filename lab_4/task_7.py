class Deque:
    def __init__(self):
        self.data = []
        self.front = 0

    def push_back(self, value):
        self.data.append(value)

    def pop_back(self):
        self.data.pop()

    def pop_front(self):
        self.front += 1

    def get_front(self):
        return self.data[self.front]

    def is_empty(self):
        return self.front == len(self.data)


def mx(array, m):
    queue = Deque()
    result = []

    for i in range(len(array)):
        while not queue.is_empty() and queue.get_front() <= i - m:
            queue.pop_front()

        while not queue.is_empty() and array[queue.data[-1]] <= array[i]:
            queue.pop_back()
        queue.push_back(i)

        if i >= m - 1:
            result.append(array[queue.get_front()])

    return result


def main():
    filename = 'input_task7_ex4'
    with open(filename, 'r', encoding='utf-8') as fi:
        n = int(fi.readline())
        arr = list(map(int, fi.readline().split()))
        m = int(fi.readline())

    print(*mx(arr, m))


if __name__ == '__main__':
    main()