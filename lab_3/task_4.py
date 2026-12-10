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
    events = []
    with open('input_task4_min', 'r', encoding='utf-8') as fi:
        s, p = map(int, fi.readline().split())
        for i_ in range(s):
            a, b = map(int, fi.readline().split())
            events.append((a, 0, -1))
            events.append((b, 2, -1))
        lst = list(map(int, fi.readline().split()))
        for i in range(p):
            events.append((lst[i], 1, i))
    randomized_quicksort(events, 0, len(events) - 1)
    points = [0] * p
    cnt = 0
    for obj in events:
        if obj[1] == 0:
            cnt += 1
        elif obj[1] == 1:
            points[obj[2]] = cnt
        else:
            cnt -= 1
    print(*points)


if __name__ == '__main__':
    main()