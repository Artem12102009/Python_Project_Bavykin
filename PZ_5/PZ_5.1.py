'''Составить функцию, которая напечатает сорок любых символов.'''

def symbols():
    try:
        symbol = input("Введите любой символ: ")
        print(symbol * 40)
    except Exception:
        print("Ошибка! Нужно ввести хотя бы один символ.")

symbols()
