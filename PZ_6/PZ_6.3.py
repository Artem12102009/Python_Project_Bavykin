'''Дан список размера N. Обнулить элементы списка, расположенные между его
минимальным и максимальным элементами (не включая минимальный и
максимальный элементы).'''

def obnulit(d):
    c = d.copy()
    i_min = c.index(min(c))
    i_max = c.index(max(c))

    a = min(i_min, i_max) + 1
    b = max(i_min, i_max)

    for i in range(a, b):
        c[i] = 0
    return c


d = [4, 1, 3, 7, 9, 2]
print(obnulit(d))


