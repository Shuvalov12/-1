numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90, -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]
index = 0 # Индекс элемента None
sum = 0 # Сумма всех остальных чисел
for i in range(len(numbers)):
    if numbers[i] == None:
        index = i
    else:
        sum += numbers[i]
numbers[index] = sum / len(numbers)

print("Измененный список:", numbers)