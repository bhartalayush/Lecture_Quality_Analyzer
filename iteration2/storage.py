import pandas as pd
import os


def save_results(
    lecture_name,
    metrics,
    scores
):

    row = {
        "lecture":
            lecture_name,

        "overall_score":
            scores["overall_score"],

        "average_wpm":
            metrics["average_wpm"],

        "pause_count":
            metrics["pause_count"],

        "example_count":
            metrics["example_count"],

        "definition_count":
            metrics["definition_count"]
    }

    file = "lectures.csv"

    if os.path.exists(file):

        df = pd.read_csv(file)

    else:

        df = pd.DataFrame()

    df = pd.concat(
        [
            df,
            pd.DataFrame([row])
        ],
        ignore_index=True
    )

    df.to_csv(
        file,
        index=False
    )