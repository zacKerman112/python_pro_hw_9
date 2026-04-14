import re


def url_check(text: str) -> list:
    """checking url with this function"""
    pattern = r"https?://[^\s]+"
    return re.findall(pattern, text)


test_text = """
Наш сайт: https://google.com. 
Також корисна стаття тут: http://example.org/path/to/page?query=1
А це просто текст.
"""

urls = url_check(test_text)

print(urls)
