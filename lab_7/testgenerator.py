def generate_test(filename, pattern, s):
    with open(filename, 'w', encoding='utf-8') as file:
        file.write(pattern + '\n')
        file.write(s + '\n')




generate_test(
    'input_task7_ex3',
    '*a*',
    'b' * 4999 + 'a' + 'b' * 5000
)