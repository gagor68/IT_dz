#Дан непустой список. Выведите его первый и последний элементы через пробел.
import random
l1 = [random.randint(1, 10) for _ in range(10)]
print(l1)
l2 = l1[0], l1[-1]
print(l2)