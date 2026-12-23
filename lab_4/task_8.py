def main():
    filename = 'input_task8_ex3'
    with open(filename, 'r', encoding='utf-8') as fi:
        n = int(fi.readline())
        expression = fi.readline().split()

        stack = []

        for element in expression:
            if element not in '+-*':
                stack.append(int(element))
            else:
                b = stack.pop()
                a = stack.pop()

                if element == '+':
                    stack.append(a + b)
                elif element == '-':
                    stack.append(a - b)
                else:
                    stack.append(a * b)

    print(stack[-1])


if __name__ == '__main__':
    main()