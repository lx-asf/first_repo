def get_sum(numbers: list[int | float]) -> int | float:
    """Напишите функцию, которая принимает список чисел и возвращает сумму всех чисел в этом списке"""

    return sum(numbers)


def get_max_and_min_digits(numbers: list) -> tuple:
    """Напишите функцию, которая принимает список и находит максимальный и минимальный элементы"""

    return max(numbers), min(numbers)


def get_avd_digits(digits: list[int | float]) -> float:
    """3. Напишите функцию, которая принимает список чисел и вычисляет среднее арифметическое элементов этого списка"""

    if not digits:
        raise ValueError("пустой список")

    return sum(digits) / len(digits)


def get_data_length(data: list) -> int:
    """4. Напишите функцию, которая принимает список и возвращает его длину"""

    return len(data)


def revers_data(data: list) -> list:
    """5. Напишите функцию, которая принимает список и разворачивает его в обратном порядке"""

    return data[::-1]


def remove_duplicates(data: list) -> list:
    """6. Напишите функцию, которая принимает список и удаляет из него повторяющиеся элементы, сохраняя порядок"""

    unique = []

    for item in data:
        if item not in unique:
            unique.append(item)
    return unique


def merge_data(first: list, second: list) -> list:
    """7. Напишите функцию, которая принимает два списка и соединяет их в один"""

    return first + second


def insert_42_at_index_3(data: list) -> None:
    """8. Напишите функцию, которая принимает список и вставляет число `42` на позицию с индексом `3`"""

    data.insert(3, 42)


def delete_all_5(data: list) -> list:
    """9. Напишите функцию, которая принимает список и удаляет из него все вхождения числа `5`"""

    return [item for item in data if item != 5]


def get_even_numbers(data: list) -> list:
    """10. Напишите функцию, которая принимает список чисел и возвращает новый список, содержащий только чётные числа"""

    return list(filter(lambda x: x % 2 == 0, data))


def count_apples(data: list) -> int:
    """11. Напишите функцию, которая принимает список и считает, сколько раз элемент `'apple'` встречается в этом списке"""

    return data.count("apple")


def filter_strings_longer_then_3(strings: list[str]) -> list[str]:
    """12. Напишите функцию, которая принимает список строк и оставляет в этом списке только строки длиной больше `3` символов"""

    return list(filter(lambda string: len(string) > 3, strings))


def get_squares(digits: list[int]) -> list[int]:
    """13. Напишите функцию, которая принимает список чисел и создаёт новый список с квадратами элементов исходного списка"""

    return [num ** 2 for num in digits]


def replace_negative_num_with_zero(data: list[int | float]) -> list[int | float]:
    """14. Напишите функцию, которая принимает список чисел и заменяет все отрицательные числа на `0`"""

    for i, value in enumerate(data):
        if value < 0:
            data[i] = 0

    return data


def sort_by_length(data: list[str]) -> list:
    """15. Напишите функцию, которая принимает список строк и сортирует его по длине строк"""

    return list(sorted(data, key=len))


def split_by_index_parity(data: list) -> tuple[list, list]:
    """16. Напишите функцию, которая принимает список и возвращает два списка:
     один с элементами на чётных индексах, другой — с элементами на нечётных"""

    even, odd = [], []

    for i in data:
        if i % 2 == 0:
            even.append(i)
        else:
            odd.append(i)
    return even, odd


def get_common_elements(first: list, second: list) -> list:
    """17. Напишите функцию, которая принимает два списка и возвращает список общих элементов"""

    return list(set(first) & set(second))


def element_counter(data: list) -> dict:
    """18. Напишите функцию, которая принимает список и возвращает словарь, где ключ — элемент списка, а значение — количество его вхождений"""

    result = {}

    for element in data:
        result[element] = result.get(element, 0) + 1

    return result


def shift_right(data: list, offset: int) -> list:
    """19. Напишите функцию, которая принимает список и число `n`, и сдвигает элементы списка на `n` позиций вправо"""

    if not data:
        return []

    offset %= len(data)
    return data[-offset:] + data[:-offset]


def remove_non_unique(data: list) -> list:
    """20. Напишите функцию, которая принимает список и удаляет из него все элементы, встречающиеся более одного раза"""

    data_dict = element_counter(data)
    return [i for i in data_dict if data_dict[i] == 1]
