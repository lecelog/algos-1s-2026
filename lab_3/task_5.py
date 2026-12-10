from random import randint


def randomized_quicksort(A, l, r):
    if l < r:
        idx = randint(l, r)
        A[l], A[idx] = A[idx], A[l]
        m = partition(A, l, r)
        randomized_quicksort(A, l, m - 1)
        randomized_quicksort(A, m + 1, r)


def partition(A, l, r):
    x = A[l]
    j = l
    for i in range(l + 1, r + 1):
        if A[i] >= x:
            j += 1
            A[i], A[j] = A[j], A[i]
    A[j], A[l] = A[l], A[j]
    return j


def main():
    with open('input_task5_max', 'r', encoding='utf-8') as fi:
        arr = list(map(int, fi.readline().split(',')))
    n = len(arr)
    randomized_quicksort(arr, 0, n - 1)

    h = 0
    for i in range(n):
        if arr[i] >= i + 1:
            h = i + 1
        else:
            break
    print(h)


if __name__ == '__main__':
    main()