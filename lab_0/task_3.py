def merge(A, p, q, r):
    L = A[p:q+1] + [float('inf')]
    R = A[q+1:r+1] + [float('inf')]
    i, j = 1, 1
    for idx in range(r - p + 1):


if __name__ == '__main__':
    filename = 'input_task3_ex2'
    with open(filename, 'r', encoding='utf-8') as fi:
        num = int(fi.readline())
    print(calc_fib_last_digit(num % 60))