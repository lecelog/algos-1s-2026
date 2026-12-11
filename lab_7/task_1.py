def dp_change(money, coins):
    INF = float('inf')
    MinNumCoins = [INF] * (money + 1)
    MinNumCoins[0] = 0

    for m in range(1, money + 1):
        for coin in coins:
            if m >= coin:
                NumCoins = MinNumCoins[m - coin] + 1

                if NumCoins < MinNumCoins[m]:
                    MinNumCoins[m] = NumCoins

    return MinNumCoins[money] if MinNumCoins[money] != INF else -1


def dp_change_limited(money, coins, counts):
    INF = float('inf')
    MinNumCoins = [INF] * (money + 1)
    MinNumCoins[0] = 0

    for coin, count in zip(coins, counts):
        power = 1

        while count > 0:
            take = min(power, count)
            value = coin * take

            for m in range(money, value - 1, -1):
                NumCoins = MinNumCoins[m - value] + take

                if NumCoins < MinNumCoins[m]:
                    MinNumCoins[m] = NumCoins

            count -= take
            power *= 2

    return MinNumCoins[money] if MinNumCoins[money] != INF else -1


def main():
    filename = 'input_task1_ex4'
    with open(filename, 'r', encoding='utf-8') as fi:
        lines = [line.strip() for line in fi if line.strip()]

    money, k = map(int, lines[0].split())
    coins = list(map(int, lines[1].split()))

    if len(lines) == 2:
        result = dp_change(money, coins)
    else:
        counts = list(map(int, lines[2].split()))
        result = dp_change_limited(money, coins, counts)

    print(result)


if __name__ == '__main__':
    main()