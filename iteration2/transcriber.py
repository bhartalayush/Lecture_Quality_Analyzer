from faster_whisper import WhisperModel

model = WhisperModel(
    "small",
    device="cpu",
    compute_type="int8"
)

def transcribe_audio(filepath):

    segments, info = model.transcribe(
        filepath,
        language="en",
        word_timestamps=True
    )

    segments = list(segments)

    transcript_parts = []

    for segment in segments:
        transcript_parts.append(
            segment.text.strip()
        )

    transcript = " ".join(transcript_parts)

    return {
        "language": info.language,
        "segments": segments,
        "transcript": transcript
    }
