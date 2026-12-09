import re


def preprocess_text(text: str) -> str:
    """
    Clean and normalize input text.
    Preserve paragraphs while removing unnecessary spaces.
    """

    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Remove unnecessary spaces and tabs
    text = re.sub(r"[ \t]+", " ", text)

    # Clean spaces around line breaks
    text = re.sub(r" *\n *", "\n", text)

    # Avoid too many blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()