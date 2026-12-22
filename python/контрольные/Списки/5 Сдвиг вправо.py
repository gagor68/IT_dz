#Дан непустой список. Переместите последний элемент в начало, сохранив порядок остальных элементов.
numbers = [7, 2, 9, 5]

t = [numbers[-1]]
for i in range(len(numbers) - 1):
    t.append (numbers[i])

numbers = t
print(numbers)