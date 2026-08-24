from collections.abc import Hashable
from copy import deepcopy
import random
from typing import Any


def create_random_person_info() -> dict:
    """Напишите функцию, которая создаёт словарь с ключами `"name"`, `"age"`, `"city"` и произвольными значениями"""

    names = ["Алексей", "Мария", "Иван", "Ольга", "Дмитрий"]
    cities = ["Москва", "Санкт-Петербург", "Казань", "Екатеринбург", "Новосибирск"]

    return {"name": random.choice(names),
            "age": random.randint(15, 100),
            "city": random.choice(cities)}


def search_in_data(data: dict, key: Hashable) -> Any | None:
    """
    Напишите функцию, которая принимает словарь и ключ,
    и возвращает значение по этому ключу или `None`, если ключ не найден
    """
    data.get(key, None)


def add_job_key(data: dict) -> None:
    """Напишите функцию, которая принимает словарь и добавляет в него новый ключ `"job"` со значением `"developer"`"""
    data["job"] = "Developer"


def delete_age_key(data: dict) -> None:
    """Напишите функцию, которая принимает словарь и удаляет из него ключ `"age"`"""
    data.pop("age", None)


def is_key_exists(data: dict, key: Hashable) -> bool:
    """Напишите функцию, которая принимает словарь и ключ, и проверяет, существует ли этот ключ в словаре"""
    return key in data


def merge_dicts(first: dict, second: dict) -> dict:
    """
    Напишите функцию, которая принимает два словаря
    и объединяет их в один (при совпадении ключей используется значение из второго словаря)
    """
    return first | second


def deep_copy_data(data: dict) -> dict:
    """Напишите функцию, которая принимает словарь и создаёт его глубокую копию"""
    return deepcopy(data)


def increment_numeric_values(data: dict) -> None:
    """Напишите функцию, которая принимает словарь и увеличивает все числовые значения в этом словаре на `1`"""

    for key, value in data.items():
        if isinstance(value, int | float) and not isinstance(value, bool):
            data[key] = value + 1


def delete_all_elements(data: dict) -> None:
    """Напишите функцию, которая принимает словарь и удаляет из него все элементы"""

    data.clear()


def invert_data(data: dict) -> dict:
    """Напишите функцию, которая принимает словарь и меняет местами ключи и значения (если значения уникальны)"""

    if len(data.values()) != len(set(data.values())):
        raise ValueError("ЗНАЧЕНИЯ НЕ УНИКАЛЬНЫ ИНВЕРСИЯ НЕ ВОЗМОЖНА")

    for value in data.values():
        if not isinstance(value, Hashable):
            raise ValueError(f"Значение {value} не может быть ключом словаря - инверсия невозможна")

    return {value: key for key, value in data.items()}


def get_keys_and_values(data: dict) -> tuple[list, list]:
    """Напишите функцию, которая принимает словарь и возвращает два списка: список всех ключей и список всех значений"""

    return list(data.keys()), list(data.values())


def get_keys_with_value_42(data: dict) -> list:
    """Напишите функцию, которая принимает словарь и находит все ключи, у которых значение равно `42`"""

    return [key for key, value in data.items() if value == 42]


def data_sort(data: dict) -> dict:
    """Напишите функцию, которая принимает словарь и сортирует его по ключам в алфавитном порядке"""
    return dict(sorted(data.items()))


def data_sort_by_vales(data: dict) -> dict:
    """Напишите функцию, которая принимает словарь и сортирует его по значениям по возрастанию"""
    return dict(sorted(data.values()))


def get_items_with_values_over_10(data: dict) -> dict:
    """
    Напишите функцию, которая принимает словарь
    и возвращает новый словарь, содержащий только те элементы, где значение больше `10`
    """
    return {key: value for key, value in data.items() if isinstance(value, (int, float)) and value >= 10}


def get_data_items(data: dict) -> list[tuple]:
    """Напишите функцию, которая принимает словарь и преобразует его в список кортежей вида `(ключ, значение)`"""

    return list(data.items())


def symbol_counter(text: str) -> dict:
    """Напишите функцию, которая принимает строку и считает, сколько раз каждый символ встречается в этой строке"""
    result = {}

    for symbol in text:
        result[symbol] = result.get(symbol, 0) + 1

    return result


def concat_data(data: dict) -> str:
    """Напишите  функцию, которая принимает словарь и преобразует его в строку формата `"key: value, key1: value1"`"""

    return ", ".join(f"{key}: {value}" for key, value in data.items())

def get_value_by_key_c() -> int:
    """
    Напишите функцию, которая извлекает значение по ключу `"c"`
    из вложенного словаря `my_amazing_dict = {"a": {"b": {"c": 2}}}`
    """
    my_amazing_dict = {"a": {"b": {"c": 2}}}
    return my_amazing_dict.get("a", {}).get("b", {}).get("c")


def get_key_by_max_value(data: dict[Hashable, int | float]) -> Hashable:
    """Напишите функцию, которая принимает словарь и находит ключ с максимальным значением"""

    if not data:
        raise ValueError("словарь пуст")

    return max(data, key=data.get)


def create_data_whith_keys_1_to_5() -> dict:
    """Напишите функцию, которая создаёт словарь, где ключи — числа от `1` до `5`, а значения — квадраты этих чисел"""
    return {num: num ** 2 for num in range(1, 6)}

