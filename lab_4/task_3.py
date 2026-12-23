def main():
    filename = 'input_task3_ex3'
    with open(filename, 'r', encoding='utf-8') as fi:
        n = int(fi.readline())
        result = []

        pairs = {')': '(', ']': '['}

        for _ in range(n):
            line = fi.readline().strip()
            stack = []
            correct = True

            for char in line:
                if char in '([':
                    stack.append(char)
                else:
                    if not stack or stack[-1] != pairs[char]:
                        correct = False
                        break
                    stack.pop()

            if stack:
                correct = False

            result.append('YES' if correct else 'NO')

    print('\n'.join(result))


if __name__ == '__main__':
    main()