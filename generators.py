# generators.py

# Генератор чисел от 1 до n
def count_up_to(n):
    for i in range(1, n + 1):
        yield i

# Проверка
for number in count_up_to(5):
    print(number)