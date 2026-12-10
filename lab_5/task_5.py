def min_heapify(A, i):
    smallest = i
    l = 2 * i + 1
    r = 2 * i + 2

    if l < len(A) and A[l] < A[smallest]:
        smallest = l
    if r < len(A) and A[r] < A[smallest]:
        smallest = r

    if smallest != i:
        A[i], A[smallest] = A[smallest], A[i]
        min_heapify(A, smallest)


def heap_replace_min(A, new):
    A[0] = new
    min_heapify(A, 0)


def build_min_heap(A):
    for i in range(len(A) // 2 - 1, -1, -1):
        min_heapify(A, i)


def main():
    filename = 'input_task5_ex2'
    with open(filename, 'r', encoding='utf-8') as fi:
        n, m = map(int, fi.readline().split())
        times = list(map(int, fi.readline().split()))

    heap = [(0, i) for i in range(n)]
    build_min_heap(heap)

    for t in times:
        time, process = heap[0]
        print(process, time)
        heap_replace_min(heap, (time + t, process))


if __name__ == '__main__':
    main()