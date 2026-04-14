import re

123 - 456 - 7890


def phone_number_check(text: str) -> list:
    """a phone-checking function with a pattern written below"""
    pattern = r"\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}"
    return re.findall(pattern, text)


test = """
Мій робочий номер (123) 456-7890, а особистий 123-456-7890. 
Також можна писати на 123.456.7890 або просто 1234567890.
"""

phones = phone_number_check(test)
print(phones)
