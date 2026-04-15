import re


def date_reverse(text: str) -> str:
    """date reversing function"""
    pattern = r"(\d{2})/(\d{2})/(\d{4})"
    replacement = r"\3-\2-\1"
    return re.sub(pattern, replacement, text)


print(date_reverse("Today is 14/04/2026"))
