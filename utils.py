import pandas as pd
from datetime import datetime


def generate_report_filename():

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    return f"product_improvement_report_{timestamp}.txt"


def convert_to_text(report):

    return report.encode("utf-8")


def dataframe_to_csv(df):

    return df.to_csv(index=False).encode("utf-8")


def show_rating_stars(rating):

    return "⭐" * int(rating)


def clean_text(text):

    if pd.isna(text):
        return ""

    return str(text).strip()


def truncate_text(text, length=120):

    if len(text) <= length:
        return text

    return text[:length] + "..."


def statistics(df):

    return {
        "Total Reviews": len(df),
        "Average Rating": round(df["rating"].mean(), 2),
        "Highest Rating": df["rating"].max(),
        "Lowest Rating": df["rating"].min()
    }


def top_rated_products(df):

    return (
        df.groupby("product")["rating"]
        .mean()
        .sort_values(ascending=False)
    )


def lowest_rated_products(df):

    return (
        df.groupby("product")["rating"]
        .mean()
        .sort_values()
    )