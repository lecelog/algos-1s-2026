def binary_search(arr, low, high, V):
    while high >= low:
        mid = low + ((high - low) // 2)
        if V == arr[mid]:
            return mid
        elif V < arr[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return -1


if __name__ == '__main__':
    filename = 'input_task4_max'
    with open(filename, 'r', encoding='utf-8') as fi:
        n = int(fi.readline())
        a = list(map(int, fi.readline().split()))
        k = int(fi.readline())
        b = list(map(int, fi.readline().split()))
        print(*[binary_search(a, 0, n - 1, value) for value in b])