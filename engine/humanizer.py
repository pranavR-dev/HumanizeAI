from main import preprocess_text
from vocabulary import replace_words
from phrase_rules import transform_phrases


def humanize_text(text: str) -> str:
    """
    Improve text readability and naturalness
    while preserving its original meaning.
    """

    # Validate input
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    if not text.strip():
        raise ValueError("Please enter some text.")

    # Step 1: Clean and normalize text
    text = preprocess_text(text)

    # Step 2: Transform common phrases first
    text = transform_phrases(text)

    # Step 3: Replace selected words
    text = replace_words(text)

    return text.strip()


# Test the humanizer
if __name__ == "__main__":

    sample_text = (
        "It is important to note that technology plays "
        "a significant role in modern society. "
        "Furthermore, artificial intelligence provides "
        "numerous benefits to people."
    )

    try:
        result = humanize_text(sample_text)

        print("\nOriginal Text:\n")
        print(sample_text)

        print("\nHumanized Text:\n")
        print(result)

    except (TypeError, ValueError) as error:
        print("Error:", error)