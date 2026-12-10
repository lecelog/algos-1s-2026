from random import randint
from sys import setrecursionlimit
setrecursionlimit(10**9)


def randomized_quicksort(A, l, r, k):
    if l < r:
        idx = randint(l, r)
        A[l], A[idx] = A[idx], A[l]
        m = partition(A, l, r)
        randomized_quicksort(A, l, m - 1, k)
        if k > m:
            randomized_quicksort(A, m + 1, r, k)


def partition(A, l, r):
    x = A[l]
    j = l
    for i in range(l + 1, r + 1):
        if A[i] <= x:
            j += 1
            A[i], A[j] = A[j], A[i]
    A[j], A[l] = A[l], A[j]
    return j


def main():
    with open('input_task8_max', 'r', encoding='utf-8') as fi:
        n, k = map(int, fi.readline().split())
        points = [None] * n
        for i in range(n):
            x, y = map(int, fi.readline().split())
            dist = x**2 + y**2
            points[i] = (dist, x, y)

    randomized_quicksort(points, 0, n - 1, k)

    for i in range(k - 1):
        _, x, y = points[i]
        print(f"[{x},{y}]", end=',')
    _, x, y = points[k - 1]
    print(f"[{x},{y}]")


if __name__ == '__main__':
    main()