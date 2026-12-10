import sys
def min_heapify(A, i, pos):
    smallest = i
    l = 2 * i + 1
    r = 2 * i + 2

    if l < len(A) and A[l][0] < A[smallest][0]:
        smallest = l
    if r < len(A) and A[r][0] < A[smallest][0]:
        smallest = r

    if smallest != i:
        A[i], A[smallest] = A[smallest], A[i]
        pos[A[i][1]] = i
        pos[A[smallest][1]] = smallest
        min_heapify(A, smallest, pos)


def heap_extract_min(A, pos):
    mn = A[0]
    last = A.pop()
    if A:
        A[0] = last
        pos[last[1]] = 0
        min_heapify(A, 0, pos)
    return mn


def heap_insert(A, item, pos):
    A.append(item)
    idx = len(A) - 1
    pos[item[1]] = idx
    heap_decrease_key(A, idx, item, pos)


def heap_decrease_key(A, i, key, pos):
    A[i] = key
    while i > 0:
        p = (i - 1) // 2
        if A[p][0] <= A[i][0]:
            break
        A[p], A[i] = A[i], A[p]
        pos[A[i][1]] = i
        pos[A[p][1]] = p
        i = p


def build_min_heap(A, pos):
    for i in range(len(A) // 2 - 1, -1, -1):
        min_heapify(A, i, pos)


def main():
    filename = 'input_task6_max'
    with open(filename, 'r', encoding='utf-8') as fi:
        n = int(fi.readline())

        heap = []

        # индекс эллемента в куче по номеру операции
        pos = [-1] * (n + 2)

        res = []

        for op_id in range(1, n + 1):
            command, *args = fi.readline().split()

            if command == 'A':
                x = int(args[0])
                heap_insert(heap, (x, op_id), pos)

            elif command == 'D':
                target_id = int(args[0])
                y = int(args[1])

                idx = pos[target_id]
                heap_decrease_key(heap, idx, (y, target_id), pos)

            elif command == 'X':
                if not heap:
                    res.append('*')
                else:
                    val, _ = heap_extract_min(heap, pos)
                    res.append(str(val))

        if res:
            sys.stdout.write('\n'.join(res) + '\n')



if __name__ == '__main__':
    main()