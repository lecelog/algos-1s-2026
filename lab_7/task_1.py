def charge(money, k, coins, counts):
    INF = 10 ** 9
    dp = [[INF] * (money + 1) for _ in range(k + 1)]

    dp[0][0] = 0

    # кол-во типов монет
    for i in range(1, k + 1):
        coin_val = coins[i - 1]
        max_count = counts[i - 1]

        # итоговая сумма
        for j in range(money + 1):
            dp[i][j] = dp[i - 1][j]

            for x in range(1, max_count + 1):
                weight = x * coin_val
                if weight > j:
                    break

                if dp[i - 1][j - weight] != INF:
                    dp[i][j] = min(dp[i][j], dp[i - 1][j - weight] + x)

    ans = dp[k][money]
    return ans if ans != INF else -1


def main():
    filename = 'input_task1_ex2'
    with open(filename, 'r', encoding='utf-8') as fi:
        money, k = map(int, fi.readline().split())
        coins = list(map(int, fi.readline().split()))
        amount = list(map(int, fi.readline().split()))
        print(charge(money, k, coins, amount))


if __name__ == '__main__':
    main()