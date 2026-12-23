def main():
    filename = 'input_task6_ex3'
    with open(filename, 'r', encoding='utf-8') as fi:
        m = int(fi.readline())

        in_stack = []
        out_stack = []
        result = []

        for _ in range(m):
            command = fi.readline().split()

            if command[0] == '+':
                value = int(command[1])
                current_min = value

                if in_stack:
                    current_min = min(value, in_stack[-1][1])

                in_stack.append((value, current_min))

            elif command[0] == '-':
                if not out_stack:
                    while in_stack:
                        value = in_stack.pop()[0]
                        current_min = value

                        if out_stack:
                            current_min = min(value, out_stack[-1][1])

                        out_stack.append((value, current_min))

                out_stack.pop()

            else:
                if not in_stack:
                    result.append(str(out_stack[-1][1]))
                elif not out_stack:
                    result.append(str(in_stack[-1][1]))
                else:
                    result.append(str(min(in_stack[-1][1], out_stack[-1][1])))

    print('\n'.join(result))


if __name__ == '__main__':
    main()