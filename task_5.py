import re


def html_tag_remove(text: str) -> str:
    """removing tag with this function"""
    pattern = r"<[^>]+>"
    clean = re.sub(pattern, "", text)
    return clean


html_content = "<h1>Привіт!</h1><p>Це текст із <a href='#'>посиланням</a>.</p>"

cleaned_content = html_tag_remove(html_content)

print(cleaned_content)
