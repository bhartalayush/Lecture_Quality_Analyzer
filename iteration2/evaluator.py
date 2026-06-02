def evaluate(metrics):

    delivery_score = 0
    content_score = 0
    structure_score = 0

    wpm = metrics["average_wpm"]

    if 110 <= wpm <= 160:
        delivery_score += 15

    elif 90 <= wpm <= 180:
        delivery_score += 10

    else:
        delivery_score += 5

    pause_count = metrics["pause_count"]

    if pause_count >= 3:
        delivery_score += 10

    else:
        delivery_score += 5

    filler_total = sum(
        metrics["fillers"].values()
    )

    if filler_total == 0:
        delivery_score += 5

    elif filler_total <= 5:
        delivery_score += 3

    examples = metrics["example_count"]

    if examples >= 3:
        content_score += 20

    elif examples >= 1:
        content_score += 10

    definitions = metrics["definition_count"]

    if definitions >= 2:
        content_score += 20

    elif definitions >= 1:
        content_score += 10

    avg_sentence = metrics[
        "avg_sentence_length"
    ]

    if 8 <= avg_sentence <= 20:
        structure_score += 30

    elif 5 <= avg_sentence <= 25:
        structure_score += 20

    else:
        structure_score += 10

    overall = (
        delivery_score
        + content_score
        + structure_score
    )

    feedback = []

    if wpm > 170:
        feedback.append(
            "Speaking pace is too fast."
        )

    if wpm < 100:
        feedback.append(
            "Speaking pace is too slow."
        )

    if examples == 0:
        feedback.append(
            "Add more examples."
        )

    if definitions == 0:
        feedback.append(
            "Definitions are missing."
        )

    if filler_total > 5:
        feedback.append(
            "Reduce filler words."
        )

    return {
        "delivery_score":
            delivery_score,

        "content_score":
            content_score,

        "structure_score":
            structure_score,

        "overall_score":
            overall,

        "feedback":
            feedback
    }