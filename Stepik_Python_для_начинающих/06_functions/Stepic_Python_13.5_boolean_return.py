"""
Stepik Tasks — Returning Boolean Values (Возвращение булевых значений)
Date: 12–13 December 2026
Topics: predicate functions, boolean expressions as return value,
        short-circuit `and`, comparisons as return, string/list predicates,
        composition (reusing is_prime), while-loop reduction
Result: 9 tasks completed

Notable achievements:
- Task 1 (triangle): one boolean expression, three inequalities joined by `and`.
- Task 2 (palindrome): return the comparison directly (text_2 == text_2[::-1]),
  no if/else True/False wrapper.
- Task 3 (one away): return counter == 1 — the condition IS the answer.
- Task 7 (password): two versions kept (counters vs list comprehensions),
  boolean chain of >= 1 checks plus length.
- Task 8 (brackets): while "()" in text reduction, return text == "".
- Task 9 (BEEGEEK): composed palindrome + prime + even predicates into one chain;
  learned to put the length guard FIRST so short-circuit protects indexing.
Personal note: A comparison already returns a bool — no need to narrate it with
if/else. Pepper tasks (explicit rules) play to my strength: translating a spec
into a boolean expression.
"""

  # Задача №1 - Is the Triangle Valid?
  # Напишите функцию is_valid_triangle(side1, side2, side3), которая принимает в качестве аргументов три натуральных числа, и возвращает значение True, если существует невырожденный треугольник со сторонами side1, side2, side3, или False в противном случае.
def is_valid_triangle(side1, side2, side3):
    return side1 + side2 > side3 and side2 + side3 > side1 and side1 + side3 > side2
side1, side2, side3 = int(input()), int(input()), int(input())
print(is_valid_triangle(side1, side2, side3))

  # Задача №2 - Палиндром
  # Напишите функцию is_palindrome(text), которая принимает в качестве аргумента строку text и возвращает значение True, если указанный текст является палиндромом, или False в противном случае.
def is_palindrome(text):
    text_2 = [text[i] for i in range(len(text)) if text[i] not in " ,.!?-"]
    return text_2 == text_2[::-1]
text = input().lower()
print(is_palindrome(text))

  # Задача №3 - Ровно в одном 1️⃣
  # Напишите функцию is_one_away(word1, word2), которая принимает в качестве аргументов два слова word1 и word2. Функция должна возвращать значение True, если слова имеют одинаковую длину и отличаются одним символом на одной и той же позиции, или False в противном случае.
def is_one_away(word1, word2):
    counter = 0
    if len(word1) == len(word2):
        for i in range(len(word1)):
            if word1[i] != word2[i]:
                counter += 1
        return counter == 1
    else:
        return False

word1, word2 = input(), input()
print(is_one_away(word1, word2))

  # Задача №4 - Змеиный регистр 🐍
  # Напишите функцию convert_to_python_case(text), которая принимает в качестве аргумента строку в «верблюжьем регистре» и преобразует его в «змеиный регистр».
def convert_to_python_case(text):
    new_text = text[0].lower()
    for i in range(1, len(text)):
        if text[i].isupper():
            new_text = new_text + "_" + text[i].lower()
        if text[i].islower() or text[i].isdigit():
            new_text = new_text + text[i]
    return new_text
text = input()
print(convert_to_python_case(text))

  # Задача №5 - Is the Number Prime?
  # Напишите функцию is_prime(num), которая принимает в качестве аргумента натуральное число и возвращает значение True, если число является простым, или False в противном случае.
def is_prime(num):
    numbers = [i for i in range(1, num + 1) if num % i == 0]
    return len(numbers) == 2 and numbers[0] == 1 and numbers[1] == num
    
num = int(input())
print(is_prime(num))

  # Задача №6 - Next Prime
  # Напишите функцию get_next_prime(num), которая принимает в качестве аргумента натуральное число num и возвращает первое простое число, большее числа num.
def is_prime(num):
    numbers = [i for i in range(1, num + 1) if num % i == 0]
    return len(numbers) == 2 and numbers[0] == 1 and numbers[1] == num

def get_next_prime(num):
    num += 1
    while not is_prime(num):
        num += 1
    return num
num = int(input())
print(get_next_prime(num)) 

  # Задача №7 - Good password 🌶️
  # Напишите функцию is_password_good(password), которая принимает в качестве аргумента строковое значение пароля password и возвращает значение True, если пароль является надёжным, или False в противном случае.
  # Пароль является надёжным, если:
  # его длина не менее 8 символов; 
  # он содержит как минимум одну заглавную букву (верхний регистр); 
  # он содержит как минимум одну строчную букву (нижний регистр);
  # он содержит хотя бы одну цифру.
def is_password_good(password):
    counter_digit = 0
    counter_lower = 0
    counter_upper = 0
    for i in range(len(password)):
        if password[i].islower():
            counter_lower += 1
        elif password[i].isupper():
            counter_upper += 1
        elif password[i].isdigit():
            counter_digit += 1
    return counter_digit >= 1 and counter_lower >= 1 and counter_upper >= 1 and len(password) >= 8

password = input()
print(is_password_good(password))

  # через списочное вырежение:
def is_password_good(password):
    counter_digit = [i for i in password if i.isdigit()]
    counter_lower = [i for i in password if i.islower()]
    counter_upper = [i for i in password if i.isupper()]
    return len(counter_digit) >= 1 and len(counter_lower) >= 1 and len(counter_upper) >= 1 and len(password) >= 8

password = input()
print(is_password_good(password))


  # Задача №8 - Правильная скобочная последовательность 🌶️
  # Напишите функцию is_correct_bracket(text), которая принимает в качестве аргумента непустую строку text, состоящую из символов ( и ) и возвращает значение True, если поступившая на вход строка является правильной скобочной последовательностью, или False в противном случае.
  # Примечание 1. Правильной скобочной последовательностью называется строка, состоящая только из символов ( и ), где каждой открывающей скобке найдётся парная закрывающая скобка (при этом каждая открывающая скобка должна быть левее соответствующей ей закрывающей скобки).
def is_correct_bracket(text):
     while "()" in text:
        text = text.replace("()", "")
     return text == ""

text = input()
print(is_correct_bracket(text))

  # Задача №9 - BEEGEEK 🐝🌶️
  # BEEGEEK наконец-то открыл свой банк, в котором используются специальные банкоматы с необычным паролем.
  # Действительный пароль BEEGEEK банка имеет вид a:b:c, где a, b и c – натуральные числа. Поскольку основатель BEEGEEK фанатеет от математики, то он решил:
  # число a – должно быть палиндромом;
  # число b – должно быть простым;
  # число c – должно быть чётным.
  # Напишите функцию is_valid_password(password), которая принимает в качестве аргумента строковое значение пароля password и возвращает значение True, если пароль является действительным паролем BEEGEEK банка, или False в противном случае.
def is_valid_password(password):
    password = password.split(":")
    return  len(password) == 3 and (password[0] == password[0][::-1]) and (len([i for i in range(1, int(password[1]) + 1) if int(password[1]) % i == 0]) == 2) and (int(password[2]) % 2 == 0)

password = input()
print(is_valid_password(password))
