'''Дан список размера N. Найти номера тех элементов список, которые больше своего
левого соседа, и количество таких элементов. Найденные номера выводить в
порядке их убывания.'''

import random

def left_sosed(a):
    nomera = []

    for i in range(len(a) -1, 0, -1):
        if a[i] > a[i - 1]:
            nomera.append(i)

    return nomera, len(nomera)


n = int(input("Введите кол-во элементов в списке: "))
a = []
for i in range(n):
    x = random.randint(1, 20)
    a.append(x)

nomera, skolko = left_sosed(a)
print("Исходный список:", a)
print("Номера по убыванию:", nomera)
print("Кол-во:", skolko)