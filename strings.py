import string
import secrets
from typing import Optional


def str_concotination(first: str, second: str) -> str:
    """Напишите функцию, которая принимает две строки
    и возвращает их конкатенацию (объединение)"""

    return f"{first}{second}"


def str_length(input_string: str) -> int:
    """Напишите функцию, которая принимает строку и возвращает длину этой строки"""

    return len(input_string)


def multiplication_of_strings(input_string: str, multiplier: int) -> str:
    """Напишите функцию, которая принимает строку и повторяет эту строку n раз"""

    return input_string * multiplier


def get_frst_and_last_symbol(input_string: str) -> Optional[tuple]:
    """Напишите функцию, которая принимает строку и возвращает первый и последний символ этой строки"""

    if len(input_string) == 0:
        return None

    return input_string[:1], input_string[-1::]


def get_3_to_5_symbol(input_string: str) -> str:
    """Напишите функцию, которая принимает строку и возвращает подстроку с 3-го по 5-й символ"""
    return input_string[2:5]


def get_a_symbol_count(input_string: str) -> int:
    """Напишите функцию, которая принимает строку и считает, сколько раз символ 'a' встречается в этой строке"""
    return input_string.count('a')


def replace_spaces(input_string: str, ) -> str:
    """Напишите функцию, которая принимает строку и заменяет все пробелы в этой строке на _ """
    return input_string.replace(" ", "_")


def get_reversed_string(input_string: str) -> str:
    """Напишите функцию, которая принимает строку и возвращает эту строку, перевёрнутую задом наперёд"""
    return input_string[::-1]


def string_upper(input_string: str) -> str:
    """Напишите функцию, которая принимает строку и переводит её в верхний регистр"""
    return input_string.upper()


def capitalize_words(input_string: str) -> str:
    """Напишите функцию, которая принимает строку и делает первую букву каждого слова в этой строке заглавной"""
    return input_string.title()


def remove_spaces(text: str) -> str:
    """Напишите функцию, которая принимает строку и удаляет лишние пробелы в начале и конце этой строки"""
    return text.strip()


def is_palindrom(input_string: str) ->bool:
    """Напишите функцию, которая принимает строку и проверяет, является ли она палиндромом"""
    return input_string == input_string[::-1]



def is_only_numbers(input_string: str) ->bool:
    """Напишите функцию, которая принимает строку и проверяет, состоит ли эта строка только из цифр"""
    return input_string.isdigit()


def is_only_letter(input_string: str) ->bool:
    """Напишите функцию, которая принимает строку и проверяет, состоит ли эта строка только из букв"""
    return input_string.isalpha()


def is_start_hello(input_string: str) ->bool:
    """Напишите функцию, которая принимает строку и проверяет, начинается ли эта строка с "Hello"""
    return input_string.startswith("Hello")


def split_string(input_string: str) -> list:
    """Напишите функцию, которая принимает строку и разбивает её по пробелам, возвращая список слов"""
    return input_string.split()


def join_string(strings: list[str]) -> str:
    """Напишите функцию, которая принимает список строк и объединяет его в одну строку через запятую"""
    return ",".join(strings)


def format_person(name: str, age: int) -> str:
    """Напишите функцию, которая принимает имя и возраст, и подставляет их в строку "Меня зовут {name}, мне {age} лет"."""
    return f"Меня зовут {name}, мне {age} лет"


def count_words(input_string: str) -> int:
    """Напишите функцию, которая принимает строку и считает количество слов в этой строке."""
    return len(input_string.split())


def count_symbols(input_string: str) -> dict:
    """Напишите функцию, которая принимает строку и возвращает словарь с количеством каждого символа в этой строке."""
    result = {}
    for char in input_string:
        result[char] = result[char] + 1
    return result

def longest_word(input_string: str) -> str:
    """Напишите функцию, которая принимает строку и находит самое длинное слово в этой строке."""
    return max(input_string.split(), key=len)


def password_generate(password_length: int = 8) -> str:
    """
    Напишите функцию, которая принимает число
    и генерирует случайный пароль заданной длины из букв, цифр и спецсимволов
    """

    digits = string.digits
    letters = string.ascii_letters
    specials = string.punctuation
    symbols = f"{digits}{letters}{specials}"

    return "".join(secrets.choice(symbols) for _ in range(password_length))