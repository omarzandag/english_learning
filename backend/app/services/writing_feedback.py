from __future__ import annotations

import re

STOP_WORDS = {
    "about",
    "after",
    "again",
    "also",
    "because",
    "been",
    "before",
    "being",
    "could",
    "from",
    "have",
    "into",
    "just",
    "more",
    "much",
    "only",
    "that",
    "their",
    "them",
    "then",
    "there",
    "these",
    "they",
    "this",
    "very",
    "were",
    "what",
    "when",
    "with",
    "would",
    "your",
}

WORD_PATTERN = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")


def analyze_writing(text: str) -> dict[str, int | str]:
    words = WORD_PATTERN.findall(text)
    word_count = len(words)
    sentences = [part.strip() for part in re.split(r"[.!?]+", text) if part.strip()]
    sentence_count = len(sentences)
    notes = ["These notes are automatic text checks, not an AI language correction."]

    if word_count < 40:
        notes.append(f"You wrote {word_count} words. Aim for at least 40 words so there is enough text to review.")
    elif word_count < 90:
        notes.append(f"Solid length at {word_count} words. One extra example would make the piece fuller.")
    else:
        notes.append(f"Good length ({word_count} words). Check that each sentence has one clear idea.")

    if sentence_count == 0:
        notes.append("Add ending punctuation so the text is divided into sentences.")
    else:
        average = word_count / sentence_count
        notes.append(f"You wrote {sentence_count} sentence(s), about {average:.0f} words each.")
        if average > 28:
            notes.append("Some sentences look long. Try splitting a long sentence into two.")
        if average < 7 and word_count >= 20:
            notes.append("Several sentences are very short. Join related ideas with and, but, or because.")

    stripped = text.strip()
    if stripped and stripped[0].isalpha() and not stripped[0].isupper():
        notes.append("Start the first sentence with a capital letter.")
    if stripped and stripped[-1] not in ".!?":
        notes.append("End the text with a period, question mark, or exclamation mark.")

    counts: dict[str, int] = {}
    for word in words:
        lowered = word.lower()
        if lowered in STOP_WORDS or len(lowered) < 4:
            continue
        counts[lowered] = counts.get(lowered, 0) + 1
    repeated = [word for word, count in sorted(counts.items(), key=lambda item: (-item[1], item[0])) if count >= 4]
    if repeated:
        notes.append(f"These words appear often: {', '.join(repeated[:3])}. A synonym can help if the repetition is accidental.")

    if any(len(word) > 3 and word.isupper() for word in words):
        notes.append("Avoid full words in capital letters unless they are abbreviations.")

    if word_count >= 30:
        variety = len({word.lower() for word in words}) / word_count
        if variety < 0.45:
            notes.append("Try varying your vocabulary so fewer words are repeated.")

    feedback = notes[0] + "\n" + "\n".join(f"• {note}" for note in notes[1:])
    return {"word_count": word_count, "sentence_count": sentence_count, "feedback": feedback}
