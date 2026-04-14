import re


def hash_tag_check(text: str) -> list:
    """a hash-tag checking function"""
    pattern = r"#[a-zA-Z0-9]+"
    return re.findall(pattern, text)


test = """Сьогодні був неймовірний день! Почав ранок із #coffee та планування нових завдань. Працювати над проектом з #Python — це суцільне задоволення, особливо коли розбираєшся з регулярними виразами.

Ось мої головні цілі на тиждень:

Вивчити #MachineLearning

Закрити всі #homework

Більше гуляти на #freshair

Дякую всім за підтримку! #coding #developer #productivity #2026
"""
check = hash_tag_check(test)
print(check)
