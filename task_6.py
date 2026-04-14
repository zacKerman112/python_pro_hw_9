import re


def validation_check(password: str) -> bool:
    """checking if the password is valid with this function"""
    pattern = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*/d)(?=.*[[@#$!%&]).{8,}$"
    if re.match(pattern, password):
        return True
    else:
        return False


print(validation_check("zAh@r13234"))
