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
        if A[i] <= x:
            j += 1
            A[i], A[j] = A[j], A[i]
    A[j], A[l] = A[l], A[j]
    return j


def main():
    with open('input_task3_min', 'r', encoding='utf-8') as fi:
        n, k = map(int, fi.readline().split())
        a = list(map(int, fi.readline().split()))
    for ost in range(k):
        group = a[ost::k]
        randomized_quicksort(group, 0, len(group) - 1)
        a[ost::k] = group
    for i in range(n - 1):
        if a[i] > a[i + 1]:
            print("НЕТ")
            exit()
    print("ДА")


if __name__ == '__main__':
    main()