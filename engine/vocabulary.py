import re
import random

# Words and their natural alternatives
VOCABULARY = {
    "important": ["significant", "essential", "valuable"],
    "significant": ["important", "meaningful", "notable"],
    "numerous": ["many", "several", "various"],
    "utilize": ["use", "apply"],
    "demonstrate": ["show", "illustrate"],
    "obtain": ["get", "receive"],
    "approximately": ["about", "roughly"],
    "assist": ["help", "support"],
    "commence": ["begin", "start"],
    "conclude": ["finish", "end"],
    "purchase": ["buy"],
    "require": ["need"],
    "additional": ["extra", "more"],
    "advantage": ["benefit", "strength"],
    "disadvantage": ["drawback", "limitation"],
    "improve": ["enhance", "develop"],
    "sufficient": ["enough", "adequate"],
    "frequently": ["often", "regularly"],
    "currently": ["now", "at present"],
    "approximately": ["around", "about"]
}


def replace_words(text: str) -> str:
    """
    Replace selected words with contextually similar alternatives.
    Preserve capitalization.
    """

    for word, alternatives in VOCABULARY.items():

        pattern = re.compile(
            r"\b" + re.escape(word) + r"\b",
            re.IGNORECASE
        )

        def replacement(match):
            original = match.group()
            new_word = random.choice(alternatives)

            if original.isupper():
                return new_word.upper()

            if original.istitle():
                return new_word.capitalize()

            return new_word

        text = pattern.sub(replacement, text)

    return text