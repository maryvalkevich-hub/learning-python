"""
Stepik Tasks — Functions With Return Value (Функции с возвратом значения)
Date: 12 December 2026
Topics: return vs print, returning lists/strings, multiple return statements,
        composition, list comprehensions as return, sorted() vs sort(),
        conditional (ternary) expression
Result: 10 tasks completed

Notable achievements:
- Task 2 (code_format): kept both versions (print-inside vs return+join) to make
  the print/return distinction explicit.
- Task 4 (math_round): explained why round() fails (banker's rounding); used
  floor(num+0.5) / int(num+0.5) instead.
- Task 8 (last_index): two approaches — copy+reverse+index arithmetic, and
  slicing [::-1] with a conditional expression; input protected via copy.
- Task 9 (find_all): realised the position is already i; one-line comprehension,
  empty list returned automatically when the symbol is absent.
- Task 10 (merge): chose sorted() (returns new) over sort() (in-place) because
  the function must return a list.
Personal note: The print/return distinction finally clicked after three days.
Return is what turns a function into a reusable building block.
"""

  # Задача №1 - Конвертер километров
  # Напишите функцию convert_to_miles(km), которая принимает в качестве аргумента расстояние в километрах и возвращает расстояние в милях. Формула для преобразования: мили = километры * 0.6214.
  # Примечание. Приведённый ниже код:
  # print(convert_to_miles(1))
  # print(convert_to_miles(5))
  # print(convert_to_miles(10))
  # должен выводить:
  # 0.6214
  # 3.107
  # 6.214
  # Без округления до 3го знака после запятой
def convert_to_miles(km):
    return km * 0.6214
km = float(input())
miles = convert_to_miles(km)
print(miles)

  # С округлением до 3го знака после занятой
def convert_to_miles(km):
    return km * 0.6214
km = float(input())
miles = convert_to_miles(km)
print(f"{miles:.3f}")

  # Задача №2 - </code>
  # Напишите функцию code_format(text), которая принимает строку текста text, оборачивает её в теги <code></code> и возвращает результат.
  # Примечание 1. Приведённый ниже код:
  # print(code_format('s = input()'))
  # print(code_format('15'))
  # print(code_format('None'))
  # должен выводить:
  # <code>s = input()</code>
  # <code>15</code>
  # <code>None</code>
  # Примечание 2. Во многих тестовых задачах мы обёртываем варианты ответа именно в теги <code></code>.
  # вариант без return
def code_format(text):
    code = ['<code>', '</code>']
    code_copy = code.copy()
    code_copy.insert(1, text)
    print(*code_copy, sep = "")

code_format(input())

   # через return
def code_format(text):
    code = ['<code>', '</code>']
    code_copy = code.copy()
    code_copy.insert(1, text)
    return "".join(code_copy)
text = input()
code_copy = code_format(text)
print(code_copy)

  # Задача №3 - Количество дней 🗓️
  # Напишите функцию get_days(month), которая принимает в качестве аргумента номер месяца и возвращает количество дней в данном месяце.
  # Примечание 1. Гарантируется, что передаваемый аргумент находится в диапазоне от 1 до 12 (включительно).
  # Примечание 2. Считайте, что год является невисокосным.
def get_days(month):
    if month in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    if month in [4, 6, 9, 11]:
        return 30
    else:
        return 28
month = int(input())
print(get_days(month))

  # Задача №4 - Математика округлит 🧠
  # Напишите функцию math_round_to_int(num), которая принимает положительное число с плавающей точкой num, округляет его до целого по математическим правилам, и возвращает результат.
  # Примечание 1. Математические правила округления: если дробная часть числа меньше 0.5, то округляем его в меньшую сторону. В противном случае округляем число в большую сторону. Например:
  # 8.25≈8
  # 8.5≈9
  # 8.75≈9
  # через модуль math
from math import floor  
def math_round_to_int(num):
    return floor(num + 0.5)
num = float(input())
print(math_round_to_int(num))

  # через int, round не применить, так как действует банковское округление
def math_round_to_int(num):
    return int(num + 0.5)
num = float(input())
print(math_round_to_int(num))

  # Задача №5 - Делители 1
  # Напишите функцию get_factors(num), принимающую в качестве аргумента натуральное число и возвращающую список всех делителей данного числа в порядке возрастания.
def get_factors(num):
    numbers = []
    for i in range(1, num + 1):
        if num % i == 0:
            numbers.append(i)
    return numbers
num = int(input())
numbers = get_factors(num)
print(numbers)

  # через списочное выражение 
def get_factors(num):
    return [i for i in range(1, num + 1) if num % i == 0]
num = int(input())
print(get_factors(num))

  # Задача №6 - Делители 2
  # Напишите функцию number_of_factors(num), принимающую в качестве аргумента число и возвращающую количество делителей данного числа.
  # Примечание 1. Используйте уже реализованную функцию get_factors(num) из предыдущей задачи.
def number_of_factors(num):
    numbers = [i for i in range(1, num + 1) if num % i == 0]
    return len(numbers)
num = int(input())
print(number_of_factors(num))

  # Задача №7 - С каждого по одному 1️⃣
  # Напишите функцию get_unique(numbers), которая принимает список целых чисел numbers и возвращает новый список без повторяющихся значений, при этом сохраняя порядок появления чисел в исходном списке.
def get_unique(numbers):
    num = []
    for i in range(len(numbers)):
        if numbers[i] not in num:
            num.append(numbers[i])
    return num
numbers = eval(input())
print(get_unique(numbers))

  # Задача №8 - Последнее вхождение 🔚
  # Напишите функцию get_last_index(data, value), которая принимает на вход список data и некоторое значение value и возвращает индекс последнего вхождения данного значения в список или текст «ERROR!» (без кавычек), если искомое значение отсутствует в списке.
  # Примечание 1. Если искомое значение встречается в списке только один раз, то нужно вернуть индекс этого вхождения.
  # что пришло в голову первым
def get_last_index(data, value):
    if value not in data:
        return "ERROR!"
    else:
        data_copy = data.copy()
        data_copy.reverse()
        max_index = (len(data) - 1) - data_copy.index(value)
        return max_index
data, value = eval(input()), eval(input())
print(get_last_index(data, value))

  # через списочное выражение
def get_last_index(data, value):
    return (len(data) - 1) - data[::-1].index(value) if value in data else "ERROR!"
data, value = eval(input()), eval(input())
print(get_last_index(data, value))

  # Задача №9 - Найти всех 👀
  # Напомним, что строковый метод find('a') возвращает местоположение первого вхождения символа a в строке. Проблема заключается в том, что данный метод не находит местоположение всех символов а.
  # Напишите функцию с именем find_all(target, symbol), которая принимает два аргумента: строку target и символ symbol и возвращает список, содержащий все местоположения этого символа в строке.
  # Примечание 1. Если указанный символ не встречается в строке, то следует вернуть пустой список.
def find_all(target, symbol):
    return [i for i in range(len(target)) if target[i] == symbol]
target, symbol = input(), input()
print(find_all(target, symbol))

  # Задача №10 - Merge lists 1
  # Напишите функцию merge(list1, list2), которая принимает в качестве аргументов два отсортированных по возрастанию списка, состоящих из целых чисел, и объединяет их в один отсортированный список.
  # Примечание 1. Можно использовать списочный метод sort(), а можно обойтись и без него. 😎
def merge(list1, list2):
    return sorted(list1 + list2)
list1 = [int(c) for c in input().split()]
list2 = [int(c) for c in input().split()]
print(merge(list1, list2))
        
