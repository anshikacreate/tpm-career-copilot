import re


def normalize_whitespace(text: str) -> str:
    text = text.replace("\r", "\n")
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"[ \t]+", " ", text)
    return text.strip()


def normalize_token(token: str) -> str:
    token = token.lower().strip()
    return re.sub(r"\s+", " ", token)
