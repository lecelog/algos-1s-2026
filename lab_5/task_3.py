class RingBuffer:
    def __init__(self, size):
        self.size = size + 1
        self.data = [0] * self.size
        self.head = 0
        self.tail = 0

    def is_empty(self):
        return self.head == self.tail

    def drop_finished(self, Ai):
        while not self.is_empty() and self.data[self.head] <= Ai:
            self.head = (self.head + 1) % self.size

    def last(self):
        return self.data[(self.tail - 1) % self.size]

    def push_back(self, value):
        if (self.tail + 1) % self.size == self.head:
            return False
        self.data[self.tail] = value
        self.tail = (self.tail + 1) % self.size
        return True


def main():
    filename = 'input_task3_max'
    with open(filename, 'r', encoding='utf-8') as fi:
        S, n = map(int, fi.readline().split())
        finish_time = RingBuffer(S)

        for _ in range(n):
            Ai, Pi = map(int, fi.readline().split())
            finish_time.drop_finished(Ai)
            if finish_time.is_empty():
                start = Ai
            else:
                start = finish_time.last()
            if not finish_time.push_back(start + Pi):
                print(-1)
            else:
                print(start)


if __name__ == '__main__':
    main()