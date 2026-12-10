def is_heap(n, heap):
    for i in range(1, n // 2 + 1):
        if (2 * i <= n) and (heap[i - 1] > heap[2 * i - 1]):
            return 'NO'
        if (2 * i + 1 <= n) and (heap[i - 1] > heap[2 * i]):
            return 'NO'
    return 'YES'


def main():
    filename = 'input_task1_min'
    with open(filename, 'r', encoding='utf-8') as fi:
        n = int(fi.readline())
        lst = list(map(int, fi.readline().split()))
    print(is_heap(n, lst))


if __name__ == '__main__':
    main()