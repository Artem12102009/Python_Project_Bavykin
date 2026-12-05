'''Дан список размера N. Обнулить элементы списка, расположенные между его
минимальным и максимальным элементами (не включая минимальный и
максимальный элементы).'''

import random

def obnulit(d):
    i_min = d.index(min(d))
    i_max = d.index(max(d))

    a = min(i_min, i_max) + 1
    b = max(i_min, i_max)

    for i in range(a, b):
        d[i] = 0
    return d

n = int(input("Введите кол-во элементов в списке: "))
d = []
for i in range(n):
    x = random.randint(1, 20)
    d.append(x)
print("Исходный список:", d)
print("Результат:", obnulit(d))


