n = 1_000_000


def generate_test(filename, commands):
    with open(filename, 'w', encoding='utf-8') as file:
        file.write(f'{n}\n')

        for command in commands:
            file.write(command + '\n')

    print(f'Создан файл: {filename}')


def test1():
    for _ in range(n // 2):
        yield '+ 123'
        yield '-'


def test2():
    for _ in range(n // 2):
        yield '+ 1000000000'

    for _ in range(n // 2):
        yield '-'


def test3():
    for i in range(n):
        yield f'+ {i}'


generate_test('input_task1_ex2', test1())
generate_test('input_task1_ex3', test2())
generate_test('input_task1_ex4', test3())