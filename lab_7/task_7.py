def main():
    filename = 'input_task7_ex2'
    with open(filename, 'r', encoding='utf-8') as file:
        pattern = file.readline().rstrip('\r\n')
        s = file.readline().rstrip('\r\n')

    i = 0
    j = 0
    star = -1
    match = 0

    while i < len(s):
        if j < len(pattern) and (pattern[j] == '?' or pattern[j] == s[i]):
            i += 1
            j += 1
        elif j < len(pattern) and pattern[j] == '*':
            star = j
            match = i
            j += 1
        elif star != -1:
            match += 1
            i = match
            j = star + 1
        else:
            print('NO')
            return

    while j < len(pattern) and pattern[j] == '*':
        j += 1

    print('YES' if j == len(pattern) else 'NO')


if __name__ == '__main__':
    main()