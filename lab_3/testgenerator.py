import random

with open('input_task5_max', 'w', encoding='utf-8') as fo:
    n = 5000
    k = 1
    lst = [str(random.randint(0, 1000)) for _ in range(n)]
    print(','.join(lst), file=fo)
