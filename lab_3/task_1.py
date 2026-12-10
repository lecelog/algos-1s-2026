from random import randint


def randomized_quicksort(A, l, r):
    if l < r:
        k = randint(l, r)
        A[l], A[k] = A[k], A[l]
        m1, m2 = partition(A, l, r)
        randomized_quicksort(A, l, m1)
        randomized_quicksort(A, m2 + 1, r)


def partition(A, l, r):
    x = A[l]
    lt = l - 1    # Последний элемент, < x
    eq = l        # Последний элемент, == x
    gt = r + 1    # Первый элемент, > x
    i = l + 1
    while i < gt:
        if A[i] < x:
            lt += 1
            A[i], A[lt] = A[lt], A[i]
            eq += 1
            i += 1
        elif A[i] == x:
            eq += 1
            i += 1
        else:
            gt -= 1
            A[i], A[gt] = A[gt], A[i]
    return lt, eq


if __name__ == '__main__':
    filename = 'input_task1_ex'
    with open(filename, 'r', encoding='utf-8') as fi:
        n = int(fi.readline())
        lst = list(map(int, fi.readline().split()))
        randomized_quicksort(lst, 0, n - 1)
        print(*lst)