def binary_search(A, x):
    left = 0
    right = len(A)

    while left < right:
        mid = (left + right) // 2

        if A[mid] < x:
            left = mid + 1
        else:
            right = mid

    return left


def subsequence(A):
    tails = []
    tails_indices = []
    previous = [-1] * len(A)

    for i in range(len(A)):
        pos = binary_search(tails, A[i])

        if pos > 0:
            previous[i] = tails_indices[pos - 1]

        if pos == len(tails):
            tails.append(A[i])
            tails_indices.append(i)
        else:
            tails[pos] = A[i]
            tails_indices[pos] = i

    sequence = []
    current = tails_indices[-1]

    while current != -1:
        sequence.append(A[current])
        current = previous[current]

    sequence.reverse()

    return len(tails), sequence


def main():
    filename = 'input_task6_ex3'
    with open(filename, 'r', encoding='utf-8') as fi:
        n = int(fi.readline())
        A = list(map(int, fi.readline().split()))

    length, sequence = subsequence(A)

    print(length)
    print(*sequence)


if __name__ == '__main__':
    main()