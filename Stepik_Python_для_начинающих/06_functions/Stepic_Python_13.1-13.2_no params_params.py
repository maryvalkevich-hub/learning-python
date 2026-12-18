"""
Stepik Tasks — Functions: Without & With Parameters
               (Функции без параметров и с параметрами)
Date: 04–09 December 2026
Topics: def, function body, calling, loops inside functions, print(end=""),
        default sep behaviour, parameters vs arguments, positional passing,
        multiple parameters, string methods as arguments, f-string zero-padding (:02),
        deduplication via not in + append
Result: 9 tasks completed (2 without parameters + 7 with parameters)

Notable achievements:
- [no params] draw_box: relied on default sep to supply the two extra spaces
  (6 written + 2 from sep = 8), keeping inner width correct without sep="".
- [no params] draw_triangle: nested for + end="" + empty print() for line breaks.
- [params] FIO: handled uppercase at input via .capitalize(), keeping the body simple.
- [params] star triangle: reused the base//2 midpoint pattern from an earlier task.
- [params] perm time: f-string :02 for zero-padded hours; kept minutes as a string
  (input already carries the leading zero, no conversion needed).
- [params] symbol counts: two lists with distinct roles — full list for counting,
  unique list for output; sorted before dedup so order comes for free.
Personal note: From the first def to reusable tools — parameters turn a fixed
function into an instrument. Solved almost without hints.
"""

# Блок 1 - Функции без параментов
  # Задача №1 - Напишите функцию draw_box(), которая выводит звёздный прямоугольник с размерами 14×10 в соответствии с образцом:
  # **********
  # *        *
  # *        *
  # *        *
  # *        *
  # *        *
  # *        *
  # *        *
  # *        *
  # *        *
  # *        *
  # *        *
  # *        *
  # **********
  # Примечание. Для вывода прямоугольника используйте цикл for.
def draw_box():
    print("*" * 10)
    for i in range(12):
        print("*", " " * 6, "*")
    print("*" * 10)

draw_box()

  # Задача №2 - Звёздный треугольник 1
  # Напишите функцию draw_triangle(), которая выводит звёздный прямоугольный треугольник с катетами, равными 10, в соответствии с образцом:
  # *
  # **
  # ***
  # ****
  # *****
  # ******
  # *******
  # ********
  # *********
  # **********
  # Примечание. Для вывода треугольника используйте цикл for.
def draw_triangle():
    for i in range(10):
        for j in range(i + 1):
            print("*", end = "")
        print()

draw_triangle()

  # Блок 2 - Функции с параметрами
  # Задача №1 - ФИО
  # Напишите функцию print_fio(name, surname, patronymic), которая принимает три параметра:
  # name – имя человека;
  # surname – фамилия человека;
  # patronymic – отчество человека;
  # а затем выводит на печать ФИО человека.
  # Примечание. Предусмотрите тот факт, что все три буквы в ФИО должны иметь верхний регистр.
def print_fio(name, surname, patronymic):
    print(f"{surname[0]}{name[0]}{patronymic[0]}")
print_fio(input().capitalize(), input().capitalize(), input().capitalize())

  # Задача №2 - Посчитай регистры 🔤
  # Хороший пароль должен содержать буквы как в верхнем, так и в нижнем регистре. Чтобы проверить, является ли пароль хорошим, нужно посчитать регистры. 😃
  # Напишите функцию print_case_counts(s), которая принимает на вход строку s и выводит для неё текст в следующем формате:
  # Букв в верхнем регистре: <U>
  # Букв в нижнем регистре: <L>
  # где <U>, <L> – количество букв в верхнем и нижнем регистрах соответственно.
  # Примечание. Обратите внимание на то, что ваша функция должна игнорировать любые небуквенные символы, так как они не имеют регистра.
def print_case_counts(s):
    U = 0
    L = 0
    for i in range(len(s)):
        if s[i].isupper():
            U += 1
        elif s[i].islower():
            L += 1
    print(f'Букв в верхнем регистре: {U}')
    print(f'Букв в нижнем регистре: {L}')

print_case_counts(input())

  # Задача №3 - Сумма цифр
  # Напишите функцию print_digit_sum(num), которая принимает одно натуральное число num и выводит на печать сумму его цифр.
def print_digit_sum(num):
    for i in range(len(num)):
        num[i] = int(num[i])
    print(sum(num))

print_digit_sum(list(input()))

  # Задача №4 - Отсортируй и выведи 📶
  # Напишите функцию print_sorted_hyphen(s), которая принимает строку s, состоящую из слов, разделённых дефисами, и выводит эти слова на одной строке в лексикографическом порядке, разделённые дефисами.
  # Примечание. Гарантируется, что в последовательности будет более одного слова.
def print_sorted_hyphen(text):
    text.sort()
    print('-'.join(text))
print_sorted_hyphen(input().split("-"))

  # Задача №5 - Звёздный треугольник ⭐
  # Напишите функцию draw_triangle(fill, base), которая принимает два параметра:
  # fill – символ заполнитель;
  # base – величина основания равнобедренного треугольника;
  # а затем выводит его.
  # Примечание. Гарантируется, что основание треугольника – нечётное число.
def draw_triangle(fill, base):
    
    n = base // 2
    for i in range(0, n + 1):
            for _ in range(i + 1):
                print(fill, end = "")
            print()
    for i in range(n , 0, -1):
        for _ in range(i):
            print(fill, end = "")
        print()
draw_triangle(input(), int(input()))

  # Задача №6 - В какое время созвон? 🕓🌶️
  # Тимур живёт в Москве, а Антон – в Перми. Каждый раз, когда они договариваются о времени созвона, Тимур говорит московское время, а Антону в уме приходится переводить его на пермское. Но иногда Антон переводит время неправильно и опаздывает на созвон, из-за чего Тимур сильно злится. Разница по времени между Москвой и Пермью составляет 2 часа (в Перми на 2 часа больше).
  # Напишите функцию print_perm_time_call(msc_time), которая принимает на вход строку – время созвона по московскому времени – в формате hh:mm и выводит время созвона по пермскому времени в следующем формате:
  # Созвон будет в HH:MM.
  # где HH:MM – время созвона по пермскому времени.
  # Примечание. Гарантируется, что время созвона по московскому времени будет не позднее 21:59.
def print_perm_time_call(msc_time):
    hours = int(msc_time[0])
    minutes = msc_time[1]
    print(f"Созвон будет в {hours + 2:02}:{minutes}.")

print_perm_time_call(input().split(":"))


  # Задача №7 - Посчитай количества 🔢🌶️
  # Напишите функцию print_symbol_counts(s), которая принимает на вход слово s и выводит для каждой буквы этого слова в лексикографическом порядке в нижнем регистре на отдельной строке количество её вхождений в это слово в следующем формате:
  # <L>: <N>
  # где <L> – некоторая буква слова s, <N> – количество вхождений этой буквы в слово s.
  # Примечание. Обратите внимание: если в слове встречается одна и та же буква в разных регистрах, то мы считаем это одной и той же буквой (см. тест №4).
def print_symbol_counts(s):
    text = list(s)
    text.sort()
    z = []
    for i in range(len(text)):
        if text[i] not in z:
            z.append(text[i])
    for j in range(len(z)):
        cut = text.count(z[j])
        print(f'{z[j]}: {cut}')

print_symbol_counts(input().lower())
