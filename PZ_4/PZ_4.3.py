suma = 0
count = 0
a = 0

while a < 4:
    b = float(input(f"Введите число {a + 1}: "))
    if b < 0:
        suma += b
        count += 1
    a += 1

print("Сумма отрицательных чисел: ", suma)
print("Количество отрицательных чисел: ", count)


