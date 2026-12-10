def max_heapify(A, i, n):
    while True:
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2

        if l < n and A[l] > A[largest]:
            largest = l
        if r < n and A[r] > A[largest]:
            largest = r

        if largest == i:
            break

        A[i], A[largest] = A[largest], A[i]
        i = largest


def build_max_heap(A):
    n = len(A)
    for i in range(n // 2 - 1, -1, -1):
        max_heapify(A, i, n)


def heap_sort_desc(A):
    n = len(A)
    build_max_heap(A)

    for end in range(n - 1, 0, -1):
        A[0], A[end] = A[end], A[0]
        max_heapify(A, 0, end)

    A.reverse()
    return A


def main():
    with open('input.txt', 'r', encoding='utf-8') as fi:
        n = map(int, fi.readline())
        A = list(map(int, fi.readline().split()))

    heap_sort_desc(A)

    with open('output.txt', 'w', encoding='utf-8') as fo:
        fo.write(' '.join(map(str, A)))


if __name__ == '__main__':
    main()