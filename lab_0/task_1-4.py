def main():
    filename = 'input_task1-4_min'
    with open(filename, 'r', encoding='utf-8') as fi:
        a, b = map(int, fi.readline().split())
    print(a + b ** 2)

if __name__ == '__main__':
    main()