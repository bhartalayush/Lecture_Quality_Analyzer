from ollama import chat


def ai_review(
    transcript,
    metrics,
    scores
):

    prompt = f"""
You are an experienced university professor.

Analyze this lecture.

TRANSCRIPT:
{transcript}

METRICS:
{metrics}

RULE-BASED SCORES:
{scores}

Evaluate:

1. Clarity
2. Structure
3. Relevance
4. Engagement
5. Completeness

Provide:

Topic Detected:
Strengths:
Weaknesses:
Suggestions:

Keep response under 200 words in a document format.
"""

    response = chat(
        model="gemma3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]