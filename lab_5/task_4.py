def min_heapify(A, i, swaps):
    smallest = i
    l = 2 * i + 1
    r = 2 * i + 2

    if l < len(A) and A[l] < A[smallest]:
        smallest = l
    if r < len(A) and A[r] < A[smallest]:
        smallest = r

    if smallest != i:
        swaps.append((i, smallest))
        A[i], A[smallest] = A[smallest], A[i]
        min_heapify(A, smallest, swaps)


def build_min_heap(A):
    swaps = []
    for i in range(len(A) // 2 - 1, -1, -1):
        min_heapify(A, i, swaps)
    return swaps


def main():
    filename = 'input_task4_ex5'
    with open(filename, 'r', encoding='utf-8') as fi:
        n = int(fi.readline())
        arr = list(map(int, fi.readline().split()))

    swaps = build_min_heap(arr)

    print(len(swaps))
    [print(i, j) for i, j in swaps]


if __name__ == '__main__':
    main()