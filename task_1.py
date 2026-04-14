import re


def email_check(email_adress: str) -> bool:
    """an email-checking function with pattern written below"""
    pattern = r"^[a-zA-Z0-9]+([\.][a-zA-Z0-9]+)@[a-zA-Z]{2,6}$"

    if re.match(pattern, email_adress):
        return True
    else:
        return False


print(email_check("example@domain.com"))
