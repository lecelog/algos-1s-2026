from random import randint
from sys import setrecursionlimit
setrecursionlimit(10**9)


def randomized_quicksort(A, l, r):
    if l < r:
        k = randint(l, r)
        A[l], A[k] = A[k], A[l]
        m = partition(A, l, r)
        randomized_quicksort(A, l, m - 1)
        randomized_quicksort(A, m + 1, r)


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
    filename = 'input_task1_ex4'
    with open(filename, 'r', encoding='utf-8') as fi:
      n = int(fi.readline())
      lst = list(map(int, fi.readline().split()))
      randomized_quicksort(lst, 0, n - 1)
      print(len(lst), len(set(lst)))
      print(*lst)

if __name__ == '__main__':
    main()