from transcriber import transcribe_audio
from analyzer import analyze_transcript
from evaluator import evaluate
from ai_evaluator import ai_review
from storage import save_results
from visualizer import plot_scores


lecture_file = "test1.wav"

print("\n===== TRANSCRIBING =====\n")

result = transcribe_audio(
    lecture_file
)

transcript = result["transcript"]

segments = result["segments"]

metrics = analyze_transcript(
    transcript,
    segments
)

scores = evaluate(
    metrics
)

try:

    review = ai_review(
        transcript,
        metrics,
        scores
    )

except Exception as e:

    review = (
        f"AI Review Failed: {e}"
    )

print("\n===== TRANSCRIPT =====\n")
print(transcript)

print("\n===== METRICS =====\n")

for key, value in metrics.items():
    print(
        f"{key}: {value}"
    )

print("\n===== SCORES =====\n")

for key, value in scores.items():
    print(
        f"{key}: {value}"
    )

print("\n===== AI REVIEW =====\n")
print(review)

save_results(
    lecture_file,
    metrics,
    scores
)

# try:
#     plot_scores()

# except:
#     pass