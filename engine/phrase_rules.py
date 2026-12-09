import re

# Common phrases and their simpler alternatives
PHRASE_RULES = {
    "it is important to note that": "importantly",
    "it should be noted that": "notably",
    "due to the fact that": "because",
    "in order to": "to",
    "at this point in time": "currently",
    "in the event that": "if",
    "for the purpose of": "for",
    "in addition to": "also",
    "as a result of": "because of",
    "a large number of": "many",
    "has the ability to": "can",
    "plays a significant role in": "is important in",
    "in the near future": "soon",
    "with regard to": "about",
    "in spite of the fact that": "although",
    "for the reason that": "because",
    "in the majority of cases": "usually",
    "on a regular basis": "regularly",
    "in the first place": "first",
    "in conclusion": "to sum up"
}


def transform_phrases(text: str) -> str:
    """Replace unnecessarily complicated phrases with simpler alternatives."""

    for phrase, replacement in PHRASE_RULES.items():
        pattern = re.compile(
            r"\b" + re.escape(phrase) + r"\b",
            re.IGNORECASE
        )

        text = pattern.sub(replacement, text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    # Fix spaces before punctuation
    text = re.sub(r"\s+([,.!?;:])", r"\1", text)

    return text.strip()