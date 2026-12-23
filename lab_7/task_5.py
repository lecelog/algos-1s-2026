def main():
    filename = 'input_task5_ex3'
    with open(filename, 'r', encoding='utf-8') as fi:
        n = int(fi.readline())
        a = list(map(int, fi.readline().split()))

        m = int(fi.readline())
        b = list(map(int, fi.readline().split()))

        l = int(fi.readline())
        c = list(map(int, fi.readline().split()))

    previous = [[0] * (l + 1) for _ in range(m + 1)]

    for i in range(1, n + 1):
        current = [[0] * (l + 1) for _ in range(m + 1)]

        for j in range(1, m + 1):
            for k in range(1, l + 1):
                if a[i - 1] == b[j - 1] == c[k - 1]:
                    current[j][k] = previous[j - 1][k - 1] + 1
                else:
                    current[j][k] = max(
                        previous[j][k],
                        current[j - 1][k],
                        current[j][k - 1]
                    )

        previous = current

    print(previous[m][l])


if __name__ == '__main__':
    main()