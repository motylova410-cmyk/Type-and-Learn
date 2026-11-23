ABBREVIATIONS = {"např.", "tj.", "tzv."}


def split_sentences(text: str) -> list[str]:
    normalized_text = " ".join(text.split())
    if not normalized_text:
        raise ValueError("Vložte prosím text k procvičování.")

    sentences = []
    current = ""

    for index, character in enumerate(normalized_text):
        current += character
        if character in ".?!":
            if character == ".":
                is_decimal_point = (
                    0 < index < len(normalized_text) - 1
                    and normalized_text[index - 1].isdigit()
                    and normalized_text[index + 1].isdigit()
                )
                last_word = current.rsplit(maxsplit=1)[-1].lower()
                if is_decimal_point or last_word in ABBREVIATIONS:
                    continue
            sentences.append(current.strip())
            current = ""

    if current.strip():
        sentences.append(current.strip())

    return sentences
