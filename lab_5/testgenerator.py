import random
#
# with open('input_task1_min', 'w', encoding='utf-8') as fo:
#     n = 10**6
#     lst = list(map(str, range(10**6, 0, -1)))
#     print(n, file=fo)
#     print(' '.join(lst), file=fo)
n = 100000
operations = []

# 30 000 добавлений
for i in range(40000):
    operations.append(f"A {100_000 + i}")

# 20 000 уменьшений ключа
for i in range(30000):
    operations.append(f"D {i + 1} {i}")

# 50 000 извлечений
for i in range(30000):
    operations.append("X")

with open("input_task6_max", "w") as f:
    f.write(str(n) + "\n")
    f.write("\n".join(operations))

print("Тест создан:", n, "операций")