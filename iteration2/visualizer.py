import pandas as pd
import matplotlib.pyplot as plt


def plot_scores():

    df = pd.read_csv(
        "lectures.csv"
    )

    plt.figure(
        figsize=(8, 5)
    )

    plt.plot(
        df["lecture"],
        df["overall_score"],
        marker="o"
    )

    plt.title(
        "Lecture Quality Scores"
    )

    plt.xlabel(
        "Lecture"
    )

    plt.ylabel(
        "Score"
    )

    plt.tight_layout()

    plt.show()