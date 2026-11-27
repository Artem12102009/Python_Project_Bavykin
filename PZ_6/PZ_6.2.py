'''Дан список размера N. Найти номера тех элементов список, которые больше своего
левого соседа, и количество таких элементов. Найденные номера выводить в
порядке их убывания.'''

def left_sosed(spisok):
    nomera = []

    for i in range(1, len(spisok)):
        if spisok[i] > spisok[i - 1]:
            nomera.append(i)

    return nomera, len(i)


a = [5, 2, 8, 10, 3, 7]
nomera, skolko = left_sosed(a)
print("Номера по убыванию: ", nomera)
print("Количество: ", skolko)