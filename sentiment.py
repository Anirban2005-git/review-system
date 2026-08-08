import pandas as pd


def classify_sentiment(rating):
    """
    Convert rating into sentiment.
    """

    if rating >= 4:
        return "Positive"

    elif rating == 3:
        return "Neutral"

    else:
        return "Negative"


def add_sentiment(df):
    """
    Add sentiment column.
    """

    df["Sentiment"] = df["rating"].apply(classify_sentiment)

    return df


def sentiment_summary(df):
    """
    Count each sentiment.
    """

    return df["Sentiment"].value_counts()


def sentiment_percentages(df):
    """
    Percentage of each sentiment.
    """

    return (
        df["Sentiment"]
        .value_counts(normalize=True)
        .mul(100)
        .round(2)
    )


def average_rating(df):

    return round(df["rating"].mean(), 2)


def top_positive_reviews(df, n=5):

    positive = df[df["Sentiment"] == "Positive"]

    return positive.head(n)


def top_negative_reviews(df, n=5):

    negative = df[df["Sentiment"] == "Negative"]

    return negative.head(n)