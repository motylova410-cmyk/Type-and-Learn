"""Choose short, original Czech text passages for typing practice."""

import re
from collections import Counter
from dataclasses import dataclass

from .sentences import split_sentences


WORD_RE = re.compile(r"\b\w+\b")
COMMON_WORDS = {
    "a", "aby", "ale", "ani", "by", "byl", "byla", "byly", "do", "i",
    "jak", "jako", "je", "jeho", "její", "jsou", "k", "ke", "která",
    "které", "který", "mezi", "na", "nebo", "o", "od", "po", "pod",
    "pro", "před", "při", "s", "se", "si", "tak", "tato", "to", "tyto",
    "u", "v", "ve", "z", "za", "ze", "že",
}
BAD_START = {"a", "ale", "i", "k", "ke", "na", "nimi", "o", "od", "po", "pro", "s", "se", "tedy", "to", "u", "v", "ve", "z", "za", "ze", "že"}
BAD_END = BAD_START | {"aby", "jako", "která", "které", "který", "nejen"}


@dataclass(frozen=True)
class Candidate:
    text: str
    start: int
    end: int
    sentence: int
    score: float


def _theme_key(word: str) -> str:
    return word[:3] if len(word) >= 4 else word


def select_excerpts(text: str, limit: int = 5) -> list[str]:
    """Return up to ``limit`` nonoverlapping 3–5-word excerpts in source order."""
    normalized = " ".join(text.split())
    if len(WORD_RE.findall(normalized)) < 3:
        raise ValueError("Vložte prosím text alespoň o třech slovech.")

    frequencies = Counter(
        _theme_key(word)
        for token in WORD_RE.findall(normalized)
        if (word := token.casefold()) not in COMMON_WORDS
    )
    candidates = []
    global_position = 0

    for sentence_index, sentence in enumerate(split_sentences(normalized)):
        words = list(WORD_RE.finditer(sentence))
        strict_candidates = []
        fallback_candidates = []
        for start in range(len(words)):
            for size in range(3, 6):
                end = start + size
                if end > len(words):
                    continue
                first = words[start].group().casefold()
                last = words[end - 1].group().casefold()
                excerpt = sentence[words[start].start():words[end - 1].end()]
                content = {word.group().casefold() for word in words[start:end]} - COMMON_WORDS
                score = sum(1 + frequencies[_theme_key(word)] for word in content)
                score += 0.2 if size == 4 else 0
                score -= 4 if any(mark in excerpt for mark in (",", ";", ":")) else 0
                tail = sentence[words[end - 1].end():].lstrip()
                score += 1.5 if not tail or tail.startswith((",", ";", ":", ".", "?", "!")) else 0
                candidate = Candidate(excerpt, global_position + start, global_position + end, sentence_index, score)
                fallback_candidates.append(candidate)
                if first not in BAD_START and last not in BAD_END:
                    strict_candidates.append(candidate)
        candidates.extend(strict_candidates or fallback_candidates)
        global_position += len(words)

    if not candidates:
        words = list(WORD_RE.finditer(normalized))
        return [normalized[words[0].start():words[min(5, len(words)) - 1].end()]]

    best_by_sentence = {}
    for candidate in candidates:
        current = best_by_sentence.get(candidate.sentence)
        if current is None or (candidate.score, -candidate.start) > (current.score, -current.start):
            best_by_sentence[candidate.sentence] = candidate

    chosen = []
    priority = sorted(best_by_sentence.values(), key=lambda item: (-item.score, item.start))
    priority += sorted(candidates, key=lambda item: (-item.score, item.start))
    for candidate in priority:
        if len(chosen) >= limit:
            break
        if any(candidate.text.casefold() == other.text.casefold() for other in chosen):
            continue
        if all(candidate.end <= other.start or candidate.start >= other.end for other in chosen):
            chosen.append(candidate)

    return [candidate.text for candidate in sorted(chosen, key=lambda item: item.start)]
