import random

with open('input_task5_max', 'w', encoding='utf-8') as fo:
    n = 10**5
    lst = [str(random.randint(0, 100)) for _ in range(n)]
    print(n, file=fo)
    print(' '.join(lst), file=fo)

