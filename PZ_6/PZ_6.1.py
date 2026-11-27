''' Сформировать и вывести целочисленный список размера 10, содержащий степени
двойки от первой до 10-й: 2, 4, 8,16, ... .'''

def stepeney():
    spisok = []

    for a in range(1, 11):
        b = 2 ** a
        spisok.append(b)

    return spisok

c = stepeney()
print("Список степеней двойки: ", c)