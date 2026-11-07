count = 0
a = 0

while a < 4:
    b = int(input(f"Введите число {a + 1}: "))
    if b % 2  == 0:
        count += 1
    a += 1

print("Количество четных чисел: ", count)