#Найдите второе по величине различное число без сортировки. Если в списке меньше двух различных чисел, выведите Нет.
import random

l1 = [random.randint(1, 10) for _ in range(10)]

print(l1)

m1 = max(l1)
count_m1 = l1.count(m1)
for i in range(count_m1):
    l1.remove(m1)
if len(l1) > 0:
    m2 = max(l1)
    print(m2)
else:
    print("нет")