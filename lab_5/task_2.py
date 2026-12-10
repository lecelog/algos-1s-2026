def main():
    filename = 'input_task2_max'
    with open(filename, 'r', encoding='utf-8') as fi:
        n = int(fi.readline())
        parent = list(map(int, fi.readline().split()))

    children = [[] for _ in range(n)]
    root = -1
    for i in range(n):
        if parent[i] == -1:
            root = i
        else:
            children[parent[i]].append(i)

    stack = [(root, 1)]
    max_height = 0
    while stack:
        v, height = stack.pop()
        if height > max_height:
            max_height = height
        for child in children[v]:
            stack.append((child, height + 1))
    print(max_height)


if __name__ == '__main__':
    main()