from faster_whisper import WhisperModel


def transcribe_audio(audio_file):
    model = WhisperModel(
        "small",
        device="cpu",
        compute_type="int8"
    )

    segments, info = model.transcribe(
        audio_file,
        language="en",
        word_timestamps=True
    )

    results = []
    previous_end = None

    for segment in segments:
        pause = 0

        if previous_end is not None:
            pause = segment.start - previous_end

        results.append({
            "start": segment.start,
            "end": segment.end,
            "text": segment.text.strip(),
            "pause_before": pause
        })

        previous_end = segment.end

    return results
