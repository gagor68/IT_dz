#Замените все отрицательные элементы исходного списка на 0. Выведите получившийся список в одну строку через пробел.
numbers = [5, -3, 2, -7, 4]
for i in range(len(numbers)):
    if numbers[i] < 0:
        numbers[i] = 0
print(numbers)