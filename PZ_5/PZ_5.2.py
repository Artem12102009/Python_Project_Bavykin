'''Описать функцию Mean(параметры), вычисляющую среднее арифметическое
AMean = (X+Y)/2 и среднее геометрическое GMean = y/X Y двух положительных
чисел X и Y. С помощью этой функции найти среднее арифметическое и среднее
геометрическое для пар (A, B), (A, C), (A, D), если даны A, B, C, D.'''

try:
    A = float(input("A: "))
    B = float(input("B: "))
    C = float(input("C: "))
    D = float(input("D: "))

    def Mean(X, Y):
        AMean = (X + Y) / 2
        GMean = (X * Y) ** 0.5
        print(X, Y, "арифм:", AMean, "геом:", GMean)

    Mean(A, B)
    Mean(A, C)
    Mean(A, D)

except ValueError:
    print("Введите числа!")
