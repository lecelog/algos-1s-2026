def optimal_sequence(n):
    dp = [0] * (n + 1)
    previous = [0] * (n + 1)

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + 1
        previous[i] = i - 1

        if i % 2 == 0 and dp[i // 2] + 1 < dp[i]:
            dp[i] = dp[i // 2] + 1
            previous[i] = i // 2

        if i % 3 == 0 and dp[i // 3] + 1 < dp[i]:
            dp[i] = dp[i // 3] + 1
            previous[i] = i // 3

    sequence = []
    current = n

    while current > 0:
        sequence.append(current)
        current = previous[current]

    sequence.reverse()

    return dp[n], sequence


def main():
    filename = 'input_task2_ex4'
    with open(filename, 'r', encoding='utf-8') as fi:
        n = int(fi.readline())

    count, sequence = optimal_sequence(n)

    print(count)
    print(*sequence)


if __name__ == '__main__':
    main()