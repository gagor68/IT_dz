#Дан непустой список. Найдите его максимальный элемент и выведите все индексы, на которых он встречается. Индексация начинается с нуля.
numbers = [4, 9, 2, 9, 6]
total = []
for i in range(len(numbers)):
    if numbers[i] == max(numbers):
        total.append(i)
print (total)  