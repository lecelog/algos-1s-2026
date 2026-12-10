def merge(arr, p, q, r):
    L = arr[p:q + 1]
    R = arr[q + 1:r + 1]
    i, j = 0, 0
    n1 = len(L)
    n2 = len(R)
    idx = p
    while (i < n1) and (j < n2):
        if L[i] <= R[j]:
            arr[idx] = L[i]
            i += 1
        else:
            arr[idx] = R[j]
            j += 1
        idx += 1
    if i < n1:
        arr[idx:r + 1] = L[i:]
    else:
        arr[idx:r + 1] = R[j:]


def merge_sort(arr, p, r):
    if p < r:
        q = (p + r) // 2
        merge_sort(arr, p, q)
        merge_sort(arr, q + 1, r)
        merge(arr, p, q, r)


if __name__ == '__main__':
    filename = 'input_task5_min'
    with open(filename, 'r', encoding='utf-8') as fi:
        n = int(fi.readline())
        lst = list(map(int, fi.readline().split()))
        merge_sort(lst, 0, n - 1)
        mid = lst[n // 2]
        cnt = 0
        for el in lst:
            if el == mid:
                cnt += 1
        if cnt > (n // 2):
            print(1)
        else:
            print(0)