import pandas as pd


FILLER_WORDS = {
    "um",
    "uh",
    "erm",
    "like",
    "actually",
    "basically",
    "literally"
}


def analyze_speech(df):
    full_text = " ".join(df["text"])

    words = full_text.lower().split()

    total_words = len(words)

    duration = df["end"].max() - df["start"].min()

    wpm = (
        total_words / duration * 60
        if duration > 0
        else 0
    )

    filler_count = sum(
        word.strip(".,!?")
        in FILLER_WORDS
        for word in words
    )

    unique_words = len(set(words))

    vocab_diversity = (
        unique_words / total_words
        if total_words > 0
        else 0
    )

    long_pauses = len(
        df[df["pause_before"] > 1.0]
    )

    avg_segment_duration = (
        (df["end"] - df["start"]).mean()
    )

    score = 100

    if wpm < 90:
        score -= 10
    elif wpm > 180:
        score -= 10

    score -= min(long_pauses * 2, 20)

    score -= min(filler_count * 2, 20)

    if vocab_diversity < 0.35:
        score -= 10

    score = max(score, 0)

    return {
        "speech_score": score,
        "words_per_minute": round(wpm, 2),
        "total_words": total_words,
        "filler_words": filler_count,
        "long_pauses": long_pauses,
        "vocabulary_diversity": round(
            vocab_diversity,
            2
        ),
        "avg_segment_duration": round(
            avg_segment_duration,
            2
        )
    }
