'''Описать функцию Mean(параметры), вычисляющую среднее арифметическое
AMean = (X+Y)/2 и среднее геометрическое GMean = y/X Y двух положительных
чисел X и Y. С помощью этой функции найти среднее арифметическое и среднее
геометрическое для пар (A, B), (A, C), (A, D), если даны A, B, C, D.'''

def Mean(X, Y):
    if X <= 0 or Y <= 0:
        return "Ошибка: числа должны быть больше нуля"

    AMean = (X + Y) / 2
    GMean = (X * Y) ** 0.5
    return AMean, GMean

try:
    A = float(input("A: "))
    B = float(input("B: "))
    C = float(input("C: "))
    D = float(input("D: "))

    print("(A, B):", Mean(A, B))
    print("(A, C):", Mean(A, C))
    print("(A, D):", Mean(A, D))

except ValueError:
    print("Ошибка: введено не число!")
