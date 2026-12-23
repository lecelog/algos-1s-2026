def main():
    filename = 'input_task2_ex3'
    with open(filename, 'r', encoding='utf-8') as fi:
        m = int(fi.readline())
        capacity = 10 ** 6
        queue = [None] * capacity

        head = 0
        tail = 0

        for _ in range(m):
            command = fi.readline().split()

            if command[0] == '+':
                queue[tail] = int(command[1])
                tail = (tail + 1) % capacity
            else:
                print(queue[head])
                queue[head] = None
                head = (head + 1) % capacity


if __name__ == '__main__':
    main()
