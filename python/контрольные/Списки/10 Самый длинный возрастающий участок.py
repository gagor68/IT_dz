#Найдите самый длинный непрерывный участок списка, в котором каждое следующее число строго больше предыдущего. Выведите элементы этого участка через пробел. Если участков одинаковой максимальной длины несколько, выведите тот, что начинается раньше. В списке есть хотя бы один элемент.
import random

l1 = [random.randint(1, 10) for _ in range(10)]
print (l1)

raise_list = []
max_raise_list = []

for i in range(len(l1)):
    print(l1[i])
    if len(raise_list) == 0:
        raise_list.append(l1[i])
    else:
        if l1[i] > raise_list[-1]:
            raise_list.append(l1[i])
        else:
            print(raise_list)
            raise_list.clear()
            raise_list.append(l1[i])
            if len(raise_list) > len(max_raise_list):
                max_raise_list = raise_list.copy()
print(max_raise_list)