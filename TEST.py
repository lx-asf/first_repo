import re
import secrets
import string
from typing import Optional



def password_generate(password_length: int = 8) -> str:
    """
    Напишите функцию, которая принимает число
    и генерирует случайный пароль заданной длины из букв, цифр и спецсимволов
    """

    digits = string.digits
    letters = string.ascii_letters
    specials = string.punctuation
    symbols = f"{digits}{letters}{specials}"

    return " ".join(secrets.choice(symbols)  for _ in range(password_length))




print(password_generate(8))
print('hello')
print(2 + 1)
print(3 + 1)

