#Найдите сумму всех чётных элементов списка. Если чётных чисел нет, выведите 0.
import random
numbers = [random.randint(1, 10) for _ in range(10)]
total = 0
for i in numbers:
    if i % 2 == 0:
        total += i
print(total)