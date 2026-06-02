import re
from collections import Counter


FILLER_WORDS = {
    "um",
    "umm",
    "uh",
    "ah",
    "like",
    "basically",
    "actually"
}


EXAMPLE_PHRASES = [
    "for example",
    "for instance",
    "consider",
    "suppose"
]


DEFINITION_PHRASES = [
    "is defined as",
    "refers to",
    "is a",
    "means"
]


def clean_text(text):

    text = text.lower()

    text = re.sub(
        r"[^\w\s]",
        "",
        text
    )

    return text


def get_words(text):

    return clean_text(text).split()


def extract_keywords(
    text,
    top_n=10
):

    stopwords = {
        "the", "a", "an",
        "is", "are",
        "was", "were",
        "to", "of",
        "and", "or",
        "for", "in",
        "on", "at",
        "by", "with",
        "we", "you",
        "they", "it",
        "this", "that",
        "will"
    }

    words = get_words(text)

    filtered = [
        word
        for word in words
        if word not in stopwords
        and len(word) > 2
    ]

    return Counter(filtered).most_common(top_n)


def count_fillers(text):

    counts = Counter(
        get_words(text)
    )

    result = {}

    for filler in FILLER_WORDS:

        if counts[filler] > 0:
            result[filler] = counts[filler]

    return result


def count_examples(text):

    text = text.lower()

    total = 0

    for phrase in EXAMPLE_PHRASES:
        total += text.count(
            phrase
        )

    return total


def count_definitions(text):

    text = text.lower()

    total = 0

    for phrase in DEFINITION_PHRASES:
        total += text.count(
            phrase
        )

    return total


def count_questions(text):

    return text.count("?")


def average_sentence_length(
    text
):

    sentences = re.split(
        r"[.!?]+",
        text
    )

    sentences = [
        s.strip()
        for s in sentences
        if s.strip()
    ]

    if len(sentences) == 0:
        return 0

    total_words = sum(
        len(sentence.split())
        for sentence in sentences
    )

    return round(
        total_words /
        len(sentences),
        2
    )


def count_pauses(
    segments,
    threshold=1.0
):

    pauses = []

    previous_end = None

    for segment in segments:

        if previous_end is not None:

            pause = (
                segment.start
                - previous_end
            )

            if pause > threshold:

                pauses.append(
                    round(
                        pause,
                        2
                    )
                )

        previous_end = (
            segment.end
        )

    return pauses


def calculate_wpm(
    transcript,
    segments
):

    total_words = len(
        transcript.split()
    )

    if not segments:
        return 0

    duration = (
        segments[-1].end
    )

    if duration == 0:
        return 0

    wpm = (
        total_words
        / duration
    ) * 60

    return round(
        wpm,
        2
    )


def analyze_transcript(
    transcript,
    segments
):

    pauses = count_pauses(
        segments
    )

    return {
        "keywords":
            extract_keywords(
                transcript
            ),

        "fillers":
            count_fillers(
                transcript
            ),

        "example_count":
            count_examples(
                transcript
            ),

        "definition_count":
            count_definitions(
                transcript
            ),

        "question_count":
            count_questions(
                transcript
            ),

        "avg_sentence_length":
            average_sentence_length(
                transcript
            ),

        "pause_count":
            len(pauses),

        "longest_pause":
            max(pauses)
            if pauses
            else 0,

        "average_wpm":
            calculate_wpm(
                transcript,
                segments
            )
    }