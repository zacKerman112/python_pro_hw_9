import re


def ip_check(adress: str) -> list:
    """finding IP with this function"""
    pattern = r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}"
    return re.findall(pattern, adress)


text = "Сервер 1: 192.168.0.1, Сервер 2: 127.0.0.1, помилка в 999.12.34.5"
print(ip_check(text))
