def main():
    filename = 'input_task7_ex4'

    with open(filename, 'r', encoding='utf-8') as fi:
        n, k = map(int, fi.readline().split())
        s = fi.readline().strip()

        beautiful = [[False] * 26 for _ in range(26)]

        for _ in range(k):
            pair = fi.readline().strip()
            a = pair[0]
            b = pair[1]
            beautiful[ord(a) - ord('a')][ord(b) - ord('a')] = True

    count = [0] * 26
    result = 0

    for c in s:
        j = ord(c) - ord('a')

        for i in range(26):
            if beautiful[i][j]:
                result += count[i]

        count[j] += 1

    print(result)


if __name__ == '__main__':
    main()